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
        widgets = {
            'date': forms.DateTimeInput(
                attrs={'type': 'datetime-local'},
                format='%Y-%m-%dT%H:%M',
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['date'].input_formats = ['%Y-%m-%dT%H:%M']

class CommentaryForm(ModelForm):
    class Meta:
        model = Commentary
        fields = ['comment']