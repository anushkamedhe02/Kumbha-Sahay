from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

app_name = 'accounts'

urlpatterns = [
    path('signup/', views.signup, name='signup'),
    path('signup/guest/', views.signup_guest, name='signup_guest'),
    path('signup/user/', views.signup_user, name='signup_user'),
    path('signup/admin/', views.signup_admin, name='signup_admin'),
    path('login/', views.CustomLoginView.as_view(template_name='accounts/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='/accounts/choose/'), name='logout'),
    path('choose/', views.choose_account, name='choose_account'),
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
]
