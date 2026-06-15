from django.urls import path
from . import views

app_name = 'missing_person'

urlpatterns = [
    path('', views.missing_persons_list, name='list'),
    path('detail/<int:pk>/', views.missing_person_detail, name='detail'),
    path('report/', views.report_missing_person, name='report'),
    path('<int:pk>/inquiry/', views.add_inquiry, name='add_inquiry'),
    path('search/', views.search_missing_persons, name='search'),
]
