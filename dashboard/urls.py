from django.urls import path
from . import views

urlpatterns = [
    path('login/', views.admin_login, name='admin_login'),
    path('logout/', views.admin_logout, name='admin_logout'),
    path('', views.dashboard_home, name='dashboard_home'),

    # Services
    path('services/', views.service_view, name='service_list'),
    path('services/add/', views.service_add, name='service_add'),
    path('services/<int:pk>/edit/', views.service_edit, name='service_edit'),
    path('services/<int:pk>/delete/', views.service_delete, name='service_delete'),

    # Portfolio
    path('portfolio/', views.portfolio_view, name='portfolio_list'),
    path('portfolio/add/', views.portfolio_add, name='portfolio_add'),
    path('portfolio/<int:pk>/edit/', views.portfolio_edit, name='portfolio_edit'),
    path('portfolio/<int:pk>/delete/', views.portfolio_delete, name='portfolio_delete'),

    # Profile
    path('profile/', views.profile_view, name='profile_view'),
    path('profile/edit/<int:pk>/', views.profile_edit, name='profile_edit'),

    # Contacts
    path('contacts/', views.contact_view, name='contact_view'),
    path('contacts/delete/<int:pk>/', views.contact_delete, name='contact_delete'),

]
