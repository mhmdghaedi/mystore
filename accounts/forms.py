from django import forms
from django.contrib.auth.models import User

class RegisterForm(forms.Form):
    full_name = forms.CharField(label="نام کامل", max_length=100)
    phone = forms.CharField(label="شماره تلفن", max_length=11)
    password = forms.CharField(label="رمز عبور", widget=forms.PasswordInput)


class LoginForm(forms.Form):
    phone = forms.CharField(label="شماره تلفن")
    password = forms.CharField(label="رمز عبور", widget=forms.PasswordInput)