from django.urls import path
from . import views

app_name = 'emergency'

urlpatterns = [
    path('', views.help, name='help'),
    path('action/assign/', views.assign_emergency, name='assign_emergency'),
    path('action/update_status/', views.update_emergency_status, name='update_emergency_status'),
]