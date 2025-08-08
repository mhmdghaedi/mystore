from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import login
from .forms import RegisterForm
from .models import Profile
from django.contrib.auth import authenticate, login
from .forms import LoginForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout


def register_view(request):
    form = RegisterForm(request.POST or None)

    if request.method == 'POST' and form.is_valid():
        full_name = form.cleaned_data['full_name']
        phone = form.cleaned_data['phone']
        password = form.cleaned_data['password']

        user = User.objects.create_user(username=phone, password=password)
        user.first_name = full_name
        user.save()

        # ذخیره شماره تلفن در مدل Profile
        profile = Profile.objects.get(user=user)
        profile.phone = phone
        profile.save()

        login(request, user)

        return redirect('home')

    return render(request, 'accounts/register.html', {'form': form})



def login_view(request):
    form = LoginForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        phone = form.cleaned_data['phone']
        password = form.cleaned_data['password']

        # چون در ثبت نام username = شماره تلفن است، اینجا از phone به عنوان username استفاده می‌کنیم
        user = authenticate(request, username=phone, password=password)
        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            form.add_error(None, "شماره تلفن یا رمز عبور اشتباه است.")

    return render(request, 'accounts/login.html', {'form': form})

@login_required
def dashboard_view(request):
    return render(request, 'accounts/dashboard.html')
def order_tracking(request):
    return render(request, 'accounts/ordertracking.html')
def user_logout(request):
    logout(request)
    return redirect('accounts:login')
