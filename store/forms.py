# store/forms.py
from django import forms

class ContactForm(forms.Form):
    name = forms.CharField(label="نام", max_length=100)
    email = forms.EmailField(label="ایمیل")
    phone = forms.CharField(label="شماره تماس", max_length=15, required=False)
    message = forms.CharField(label="پیام", widget=forms.Textarea)
