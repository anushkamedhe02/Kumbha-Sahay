from django import forms
from .models import MissingPerson, MissingPersonInquiry

class MissingPersonForm(forms.ModelForm):
    class Meta:
        model = MissingPerson
        fields = [
            'name', 'age', 'gender', 'description',
            'reporter_name', 'reporter_phone', 'reporter_email', 'relationship',
            'last_seen_location', 'last_seen_time', 'last_seen_description',
            'photo', 'identifying_features', 'medical_conditions', 'behavioral_notes'
        ]
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Full name'}),
            'age': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Age'}),
            'gender': forms.Select(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Height, build, complexion, hair color, clothes worn...'}),
            'reporter_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Your name'}),
            'reporter_phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Your phone number'}),
            'reporter_email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Your email (optional)'}),
            'relationship': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g., Father, Mother, Friend, Spouse'}),
            'last_seen_location': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Last known location in Nashik (e.g., Ramkund area)'}),
            'last_seen_time': forms.DateTimeInput(attrs={'class': 'form-control', 'type': 'datetime-local'}),
            'last_seen_description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'What were they doing? Who were they with?'}),
            'photo': forms.FileInput(attrs={'class': 'form-control'}),
            'identifying_features': forms.Textarea(attrs={'class': 'form-control', 'rows': 2, 'placeholder': 'Scars, tattoos, glasses, jewelry...'}),
            'medical_conditions': forms.Textarea(attrs={'class': 'form-control', 'rows': 2, 'placeholder': 'Diabetes, heart condition, etc...'}),
            'behavioral_notes': forms.Textarea(attrs={'class': 'form-control', 'rows': 2, 'placeholder': 'Shy, friendly, disoriented...'}),
        }


class MissingPersonInquiryForm(forms.ModelForm):
    class Meta:
        model = MissingPersonInquiry
        fields = ['inquirer_name', 'inquirer_phone', 'location_spotted', 'spotted_time', 'inquiry_text']
        widgets = {
            'inquirer_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Your name'}),
            'inquirer_phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Your contact number'}),
            'location_spotted': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Where did you see them?'}),
            'spotted_time': forms.DateTimeInput(attrs={'class': 'form-control', 'type': 'datetime-local'}),
            'inquiry_text': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'What information do you have? Description of sighting...'}),
        }
