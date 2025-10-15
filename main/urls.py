from django.urls import path
from django.contrib.auth import views as auth_views
from .views.main_views import home_view, contact_submit, portfolio_view

urlpatterns = [
    path('', home_view, name='home'),
    path('submit/', contact_submit, name='contact_submit'),
    path('portfolio/', portfolio_view, name='portfolio'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
]
