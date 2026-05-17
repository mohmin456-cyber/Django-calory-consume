from django import forms
from .models import *
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm

class RegisterForm(UserCreationForm):
    
    class Meta:
        model = UserModel
        fields = ['username', 'email', 'password1', 'password2']



class LoginForm(AuthenticationForm):
    
    class Meta:
        model = UserModel
        fields = ['username', 'password']


class ProfileUpdateForm(forms.ModelForm):
    
    class Meta:
        model = ProfileUpdateModel
        fields = '__all__'
        exclude = ['user', 'bmr']



class CaloryForm(forms.ModelForm):
    
    class Meta:
        model = CaloryModel
        fields = '__all__'
        exclude = ['user']


