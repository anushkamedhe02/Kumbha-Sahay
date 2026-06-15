from django.urls import path
from . import views

app_name = 'map'

urlpatterns = [
    path('', views.live_map, name='live_map'),
]