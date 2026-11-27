from django.shortcuts import render
from django.urls import reverse_lazy
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView, FormView, CreateView
from .forms import *
from .models import *

# Create your views here.
class MyRegistrationView(CreateView):
    form_class = UserCreateForm
    template_name = 'register.html'
    success_url = "profile"

class VehicleView(ListView):
    model = Vehicle
    template_name = 'list.html'
    context_object_name = 'vehicle'

class RequestView(FormView):
    form_class = UserCreateForm
    template_name = 'request.html'
    success_url = "profile"