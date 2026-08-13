from django import forms
from .models import Doctor

class DoctorForm(forms.ModelForm):
    class Meta:
        model = Doctor
        fields = ['name', 'specialization', 'phone', 'email', 'available_timings', 'availability_status', 'is_available']
        labels = {
            'name': '👨‍⚕️ Doctor Full Name',
            'specialization': '🩺 Specialization',
            'phone': '📞 Phone Number',
            'email': '📧 Email Address',
            'available_timings': '🕒 Custom OPD Timings / Hours',
            'availability_status': '🟢 Availability Status',
            'is_available': 'Is Available for Booking?',
        }
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Dr. Full Name'}),
            'specialization': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. Cardiologist, Neurologist'}),
            'phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '+91 9876543210'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'doctor@hospital.com'}),
            'available_timings': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. 09:00 AM - 01:00 PM, 04:00 PM - 08:00 PM'}),
            'availability_status': forms.Select(attrs={'class': 'form-control'}),
            'is_available': forms.CheckboxInput(attrs={'style': 'transform: scale(1.3); margin-left: 10px;'}),
        }

