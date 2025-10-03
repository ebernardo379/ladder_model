from django import forms
from django.contrib.auth.forms import UserCreationForm

from .models import scUser

class RegistrationForm(UserCreationForm):
    email = forms.EmailField(max_length=256, help_text='Email address must be unique.')

    class Meta:
        model = scUser
        fields = ("email", "username", "password1", "password2")
