from django.shortcuts import render
from django.http import JsonResponse
from .models import Emergency
from django.views.decorators.csrf import csrf_exempt
from django.contrib.admin.views.decorators import staff_member_required
from django.shortcuts import get_object_or_404

def help(request):
    # Support AJAX POST submissions for ambulance/medical/report actions
    if request.method == 'POST' and request.headers.get('x-requested-with') == 'XMLHttpRequest':
        action = request.POST.get('action', 'report')
        name = request.POST.get('name', '')
        phone = request.POST.get('phone', '')
        location = request.POST.get('location', '')
        victim = request.POST.get('victim', '')
        description = request.POST.get('description', '')
        priority = request.POST.get('priority', 'medium')

        # create Emergency record
        e = Emergency.objects.create(
            type='ambulance' if action == 'ambulance' else 'medical' if action == 'medical' else 'complaint',
            description=description or victim or f"Request by {name}",
            location=location,
            contact_info=phone or name,
            priority=priority,
        )
        return JsonResponse({'status': 'ok', 'message': 'Submitted', 'id': e.id})

    return render(request, 'emergency/help.html')


@staff_member_required
def assign_emergency(request):
    if request.method == 'POST' and request.headers.get('x-requested-with') == 'XMLHttpRequest':
        eid = request.POST.get('id')
        assignee = request.POST.get('assignee')
        e = get_object_or_404(Emergency, pk=eid)
        # store assignee in contact_info field for simplicity
        e.contact_info = assignee or e.contact_info
        e.status = 'in_progress'
        e.save()
        return JsonResponse({'status': 'ok', 'message': 'Assigned'})
    return JsonResponse({'status': 'error', 'message': 'Invalid'})


@staff_member_required
def update_emergency_status(request):
    if request.method == 'POST' and request.headers.get('x-requested-with') == 'XMLHttpRequest':
        eid = request.POST.get('id')
        status = request.POST.get('status')
        e = get_object_or_404(Emergency, pk=eid)
        if status in ['pending', 'in_progress', 'resolved']:
            e.status = status
            e.save()
            return JsonResponse({'status': 'ok', 'message': 'Status updated'})
    return JsonResponse({'status': 'error', 'message': 'Invalid'})
