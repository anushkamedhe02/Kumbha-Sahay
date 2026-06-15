from django.shortcuts import render, redirect
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db import IntegrityError
from .models import Volunteer

def register(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        skills = request.POST.getlist('skills')
        id_proof = request.FILES.get('id_proof')
        
        try:
            # Use get_or_create to avoid duplicate email errors
            volunteer, created = Volunteer.objects.get_or_create(
                email=email,
                defaults={
                    'name': name,
                    'phone': phone,
                    'skills': skills,
                    'id_proof': id_proof
                }
            )
            
            # If volunteer already existed, update the record
            if not created:
                volunteer.name = name
                volunteer.phone = phone
                volunteer.skills = skills
                if id_proof:
                    volunteer.id_proof = id_proof
                volunteer.save()
                messages.warning(request, 'You have already registered. Your information has been updated.')
            else:
                messages.success(request, f'Welcome {name}! Your registration is successful.')
            
            return redirect('volunteers:registration_success', volunteer_id=volunteer.id)
        
        except Exception as e:
            messages.error(request, f'Registration failed: {str(e)}')
            return render(request, 'volunteers/register.html')
    
    return render(request, 'volunteers/register.html')

def registration_success(request, volunteer_id):
    """Display success page after volunteer registration"""
    try:
        volunteer = Volunteer.objects.get(id=volunteer_id)
        return render(request, 'volunteers/registration_success.html', {'volunteer': volunteer})
    except Volunteer.DoesNotExist:
        messages.error(request, 'Volunteer record not found.')
        return redirect('volunteers:register')

@login_required(login_url='accounts:login')
def volunteer_list(request):
    """View to list all volunteers - accessible to authenticated staff/admin users"""
    # Check if user is staff or admin
    if not request.user.is_staff and not request.user.groups.filter(name='Administrator').exists():
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('home')
    
    volunteers = Volunteer.objects.all()
    return render(request, 'volunteers/list.html', {'volunteers': volunteers})
