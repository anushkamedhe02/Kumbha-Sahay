from django.shortcuts import render
from django.conf import settings

def live_map(request):
    context = {
        'GOOGLE_MAPS_API_KEY': getattr(settings, 'GOOGLE_MAPS_API_KEY', ''),
    }
    return render(request, 'map/live_map.html', context)
