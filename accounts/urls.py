from django.urls import path
from .views import register_view, login_view
from . import views

app_name = 'accounts'

urlpatterns = [
    path('register/', register_view, name='register'),
    path('login/', login_view, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('dashboard/', views.dashboard_view, name='dashboard'),
    path('order-tracking/', views.order_tracking, name='order_tracking'),

]
