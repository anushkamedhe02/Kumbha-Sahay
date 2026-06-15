from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth import views as auth_views
from django.contrib.auth.decorators import user_passes_test
from django.contrib.admin.views.decorators import staff_member_required
from .forms import SignUpForm
from volunteers.models import Volunteer
from accommodation.models import Accommodation, Booking
from missing_person.models import MissingPerson
from django.contrib.auth.models import Group, Permission
from django.core.mail import send_mail
from django.conf import settings
from django.contrib import messages
try:
    # optional import if emergency app exists
    from emergency.models import EmergencyRequest
except Exception:
    EmergencyRequest = None


def signup(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            role = form.cleaned_data.get('role')
            # Ensure groups exist
            admin_group, _ = Group.objects.get_or_create(name='Administrator')
            vol_group, _ = Group.objects.get_or_create(name='Volunteer')
            guest_group, _ = Group.objects.get_or_create(name='Guest')
            # Give Administrator all permissions if empty
            if not admin_group.permissions.exists():
                perms = Permission.objects.all()
                admin_group.permissions.set(perms)
            # assign group based on role
            if role == 'volunteer':
                user.groups.add(vol_group)
                Volunteer.objects.get_or_create(email=user.email, defaults={'name': user.username, 'phone': '', 'skills': []})
            else:
                user.groups.add(guest_group)
            # send signup email (console)
            try:
                send_mail(
                    'Welcome to KUMBHA-SAHAY',
                    f'Hello {user.username},\n\nThanks for signing up as {role}.',
                    settings.DEFAULT_FROM_EMAIL,
                    [user.email],
                    fail_silently=True,
                )
            except Exception:
                pass
            login(request, user)
            messages.success(request, 'Account created. Welcome!')
            return redirect('home')
    else:
        form = SignUpForm()
    return render(request, 'accounts/signup.html', {'form': form})


def signup_guest(request):
    # Force role to guest
    if request.method == 'POST':
        post = request.POST.copy()
        post['role'] = 'guest'
        form = SignUpForm(post)
        if form.is_valid():
            user = form.save()
            guest_group, _ = Group.objects.get_or_create(name='Guest')
            user.groups.add(guest_group)
            login(request, user)
            messages.success(request, 'Signed up as Guest.')
            return redirect('home')
    else:
        form = SignUpForm(initial={'role': 'guest'})
    return render(request, 'accounts/signup.html', {'form': form, 'signup_type': 'Guest'})


def signup_user(request):
    # Force role to volunteer/user
    if request.method == 'POST':
        post = request.POST.copy()
        post['role'] = 'volunteer'
        form = SignUpForm(post)
        if form.is_valid():
            user = form.save()
            vol_group, _ = Group.objects.get_or_create(name='Volunteer')
            user.groups.add(vol_group)
            Volunteer.objects.get_or_create(email=user.email, defaults={'name': user.username, 'phone': '', 'skills': []})
            login(request, user)
            messages.success(request, 'Signed up as User.')
            return redirect('home')
    else:
        form = SignUpForm(initial={'role': 'volunteer'})
    return render(request, 'accounts/signup.html', {'form': form, 'signup_type': 'User'})


def signup_admin(request):
    # Admin signup requires a secret code (set in settings.ADMIN_SIGNUP_CODE)
    from django.contrib.auth.forms import UserCreationForm
    from django.contrib.auth.models import User
    if request.method == 'POST':
        code = request.POST.get('admin_code', '')
        if code == getattr(settings, 'ADMIN_SIGNUP_CODE', ''):
            form = UserCreationForm(request.POST)
            email = request.POST.get('email')
            if form.is_valid():
                user = form.save()
                if email:
                    user.email = email
                    user.save()
                admin_group, _ = Group.objects.get_or_create(name='Administrator')
                if not admin_group.permissions.exists():
                    admin_group.permissions.set(Permission.objects.all())
                user.groups.add(admin_group)
                user.is_staff = True
                user.save()
                login(request, user)
                messages.success(request, 'Administrator account created.')
                return redirect('accounts:admin_dashboard')
        else:
            form = UserCreationForm()
            return render(request, 'accounts/signup_admin.html', {'form': form, 'error': 'Invalid admin code'})
    else:
        form = UserCreationForm()
    return render(request, 'accounts/signup_admin.html', {'form': form})


def choose_account(request):
    """Show a simple chooser after logout to let the user pick login/signup paths."""
    return render(request, 'accounts/choose_account.html')


class CustomLoginView(auth_views.LoginView):
    """Custom LoginView that redirects staff/admin users to admin dashboard."""
    def form_valid(self, form):
        response = super().form_valid(form)
        user = self.request.user
        if user.is_authenticated and user.is_staff:
            return redirect('accounts:admin_dashboard')
        return response


@staff_member_required
def admin_dashboard(request):
    # Aggregate key counts and recent items
    volunteers = Volunteer.objects.all()
    accommodations = Accommodation.objects.all()
    bookings = Booking.objects.all()
    missing = MissingPerson.objects.all()
    # emergency handling - gracefully handle if app missing
    try:
        from emergency.models import EmergencyRequest
        emergencies = EmergencyRequest.objects.all()
    except Exception:
        emergencies = []

    context = {
        'volunteers_count': volunteers.count(),
        'accommodations_count': accommodations.count(),
        'bookings_count': bookings.count(),
        'missing_count': missing.count(),
        'volunteers': volunteers[:20],
        'accommodations': accommodations[:20],
        'bookings': bookings[:20],
        'missing_persons': missing[:20],
        'emergencies': emergencies[:20] if emergencies is not None else [],
    }
    return render(request, 'accounts/admin_dashboard.html', context)
