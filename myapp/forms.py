from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm, UserChangeForm, PasswordChangeForm
from .models import CustomUser



# Registrstions forms Structure
class RegistrationForm(UserCreationForm):
    username = forms.CharField(widget=forms.TextInput(
        attrs={"class": "form-control border-primary",}),
        )
    first_name = forms.CharField(widget=forms.TextInput(
        attrs={"class": "form-control border-primary", 'placeholder' : 'Enter Your First Name'}),
        )
    last_name = forms.CharField(widget=forms.TextInput(
        attrs={"class": "form-control border-primary",'placeholder' : 'Enter Your Last Name'}),
        )
    email = forms.CharField(widget=forms.EmailInput(
        attrs={"class": "form-control border-primary",'placeholder' : 'abc1223@gmail.com'}),
        )
    mobile = forms.CharField(widget=forms.NumberInput(
        attrs={"class": "form-control border-primary",'placeholder' : 'Enter Your Mobile Number'}),
        )
    password1 = forms.CharField(
        label = 'Enter Password',
        widget=forms.PasswordInput(
        attrs={"class": "form-control border-primary",'placeholder' : 'Enter a Password'}),)
    
    password2 = forms.CharField(
        label = 'Re-Enter Password',
        widget=forms.PasswordInput(
        attrs={"class": "form-control border-primary",'placeholder' : 'Re-Enter Your Password'}),
        )

    class Meta:
        model = CustomUser
        fields = ("username","first_name","last_name", "email", "mobile")



# Login forms Structure
class LoginForm(AuthenticationForm):
    username = forms.CharField(widget=forms.TextInput(
        attrs={"class": "form-control border-primary"})
        )
    password = forms.CharField(
            label = 'Enter Password',
            widget=forms.PasswordInput(
            attrs={"class": "form-control border-primary"}))


            