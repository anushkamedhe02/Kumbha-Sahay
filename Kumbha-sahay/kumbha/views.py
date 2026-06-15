from django.shortcuts import render, redirect


def landing(request):
    """Landing page for unauthenticated users with login/signup options."""
    return render(request, 'landing.html')


def home(request):
    # If an authenticated staff/admin visits home, send them to admin dashboard
    if request.user.is_authenticated and request.user.is_staff:
        return redirect('accounts:admin_dashboard')
    return render(request, 'home.html')