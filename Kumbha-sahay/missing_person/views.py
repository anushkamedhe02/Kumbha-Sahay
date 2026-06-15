from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db.models import Q
from .models import MissingPerson, MissingPersonInquiry, MissingPersonAlert
from .forms import MissingPersonForm, MissingPersonInquiryForm

def missing_persons_list(request):
    """Display list of all missing persons"""
    search_query = request.GET.get('q', '')
    status_filter = request.GET.get('status', '')
    
    missing_persons = MissingPerson.objects.all()
    
    if search_query:
        missing_persons = missing_persons.filter(
            Q(name__icontains=search_query) |
            Q(last_seen_location__icontains=search_query) |
            Q(description__icontains=search_query)
        )
    
    if status_filter:
        missing_persons = missing_persons.filter(status=status_filter)
    
    active_alerts = MissingPersonAlert.objects.filter(
        missing_person__status__in=['reported', 'searching']
    ).order_by('-created_date')[:5]
    
    context = {
        'missing_persons': missing_persons,
        'active_alerts': active_alerts,
        'search_query': search_query,
        'status_filter': status_filter,
    }
    return render(request, 'missing_person/missing_persons_list.html', context)


def missing_person_detail(request, pk):
    """Display detailed information about a specific missing person"""
    missing_person = get_object_or_404(MissingPerson, pk=pk)
    inquiries = missing_person.inquiries.all()
    alerts = missing_person.alerts.all()
    
    context = {
        'missing_person': missing_person,
        'inquiries': inquiries,
        'alerts': alerts,
    }
    return render(request, 'missing_person/missing_person_detail.html', context)


def report_missing_person(request):
    """Form to report a missing person"""
    # Admins/staff should not submit missing person reports via public form
    if request.user.is_authenticated and request.user.is_staff:
        messages.info(request, 'Administrators should manage missing person records via the admin site.')
        return redirect('accounts:admin_dashboard')
    if request.method == 'POST':
        form = MissingPersonForm(request.POST, request.FILES)
        if form.is_valid():
            missing_person = form.save()
            messages.success(request, f'{missing_person.name} has been reported as missing. Case ID: {missing_person.id}')
            return redirect('missing_person:detail', pk=missing_person.pk)
    else:
        form = MissingPersonForm()
    
    context = {'form': form}
    return render(request, 'missing_person/report_missing_person.html', context)


def add_inquiry(request, pk):
    """Add an inquiry/sighting information about a missing person"""
    missing_person = get_object_or_404(MissingPerson, pk=pk)
    # Admins should not file sighting inquiries via public form
    if request.user.is_authenticated and request.user.is_staff:
        messages.info(request, 'Administrators should add inquiries from the admin site.')
        return redirect('accounts:admin_dashboard')
    
    if request.method == 'POST':
        form = MissingPersonInquiryForm(request.POST)
        if form.is_valid():
            inquiry = form.save(commit=False)
            inquiry.missing_person = missing_person
            inquiry.save()
            
            # Mark as needing follow-up if location spotted
            if inquiry.location_spotted:
                inquiry.follow_up_needed = True
                inquiry.save()
            
            messages.success(request, 'Thank you for the information! We will follow up with you.')
            return redirect('missing_person:detail', pk=pk)
    else:
        form = MissingPersonInquiryForm()
    
    context = {
        'form': form,
        'missing_person': missing_person,
    }
    return render(request, 'missing_person/add_inquiry.html', context)


def search_missing_persons(request):
    """Advanced search for missing persons"""
    missing_persons = MissingPerson.objects.all()
    
    if request.method == 'POST':
        name = request.POST.get('name', '')
        location = request.POST.get('location', '')
        age_min = request.POST.get('age_min', '')
        age_max = request.POST.get('age_max', '')
        gender = request.POST.get('gender', '')
        status = request.POST.get('status', '')
        
        if name:
            missing_persons = missing_persons.filter(name__icontains=name)
        if location:
            missing_persons = missing_persons.filter(last_seen_location__icontains=location)
        if age_min:
            missing_persons = missing_persons.filter(age__gte=int(age_min))
        if age_max:
            missing_persons = missing_persons.filter(age__lte=int(age_max))
        if gender:
            missing_persons = missing_persons.filter(gender=gender)
        if status:
            missing_persons = missing_persons.filter(status=status)
    
    context = {
        'missing_persons': missing_persons,
    }
    return render(request, 'missing_person/search_missing_persons.html', context)
