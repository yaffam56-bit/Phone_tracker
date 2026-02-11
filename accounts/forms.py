from django import forms
from .models import UserAccount

class RegisterForm(forms.ModelForm):
    class Meta:
        model = UserAccount
        fields = ["nom", "prenom", "email", "password"]
        widgets = {
            "password": forms.PasswordInput(),
        }
from django import forms
from .models import UserAccount

class RegisterForm(forms.ModelForm):
    class Meta:
        model = UserAccount
        fields = ["nom", "prenom", "email", "password", "role"]
        widgets = {
            "password": forms.PasswordInput(),
        }
class LoginForm(forms.Form):
    email = forms.EmailField()
    password = forms.CharField(widget=forms.PasswordInput)
from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class RegisterForm(UserCreationForm):
    email = forms.EmailField()

    class Meta:
        model = User
        fields = ["username", "email", "first_name", "last_name", "password1", "password2"]
class LoginForm(forms.Form):
    username = forms.CharField()
    password = forms.CharField(widget=forms.PasswordInput)
