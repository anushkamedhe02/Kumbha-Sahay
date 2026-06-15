from django.urls import path
from . import views

app_name = 'volunteers'

urlpatterns = [
    path('register/', views.register, name='register'),
    path('registration-success/<int:volunteer_id>/', views.registration_success, name='registration_success'),
    path('list/', views.volunteer_list, name='volunteer_list'),
]