from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class SignUpForm(UserCreationForm):
    email = forms.EmailField(required=True)
    role = forms.ChoiceField(choices=(('guest','Guest'),('volunteer','Volunteer')),
                             required=True)

    class Meta:
        model = User
        fields = ('username','email','role','password1','password2')
