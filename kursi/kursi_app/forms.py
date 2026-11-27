from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.forms import ModelForm
from .models import *

class UserCreateForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = MyUser
        fields = ['username', 'email', 'phone']

class RequestForm(ModelForm):
    class Meta:
        model = Request
        fields = ['vehicle', 'date', 'payment']
