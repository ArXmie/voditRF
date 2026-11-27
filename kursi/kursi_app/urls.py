from django.urls import path
from django.contrib.auth.views import LoginView
from .views import *

urlpatterns = [
    path('login/', LoginView.as_view(), name='login'),
    path('register/', MyRegistrationView.as_view(), name='register'),
    path('profile/', ProfileView, name='profile'),
    path('request/', RequestView.as_view(), name='request'),
    path('request/<int:pk>/', RequestPKView, name='request-detail'),
    path('', VehicleView.as_view(), name='list')
]