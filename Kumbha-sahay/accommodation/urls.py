from django.urls import path
from . import views

app_name = 'accommodation'

urlpatterns = [
    path('', views.booking, name='booking'),
    path('list/<str:type>/', views.list_by_type, name='accommodation_list'),
    path('<int:pk>/book/', views.book_accommodation, name='book_accommodation'),
    path('success/<int:booking_id>/', views.booking_success, name='booking_success'),
]