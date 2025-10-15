from django import forms
from django.contrib.auth.models import User
from .models import Service, Portfolio, Profile


class ServiceForm(forms.ModelForm):
    class Meta:
        model = Service
        fields = ['title', 'tag', 'description', 'image']


class PortfolioForm(forms.ModelForm):
    class Meta:
        model = Portfolio
        fields = ['title', 'tag', 'description', 'image']


class UserUpdateForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'email']


class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = [
            'name', 'bio', 'phone', 'image', 'login','password', 'cv_link', 'telegram',
            'linkedin', 'youtube', 'instagram', 'facebook'
        ]
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'phone': forms.TextInput(attrs={'class': 'form-control'}),
            'login': forms.TextInput(attrs={'class': 'form-control'}),
            'bio': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'image': forms.FileInput(attrs={'class': 'form-control'}),
        }