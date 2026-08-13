from django import forms
from .models import Patient, MedicalReport

class PatientForm(forms.ModelForm):
    gender = forms.ChoiceField(
        choices=Patient.GENDER_CHOICES,
        widget=forms.Select(attrs={'class': 'form-control'}),
        initial='Male'
    )

    class Meta:
        model = Patient
        fields = ['name', 'age', 'gender', 'phone', 'disease', 'doctor', 'assigned_doctor']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Patient Full Name'}),
            'age': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Age in years'}),
            'phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Phone Number'}),
            'disease': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Diagnosis / Symptoms'}),
            'doctor': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Doctor Name (Optional text)'}),
            'assigned_doctor': forms.Select(attrs={'class': 'form-control'}),
        }


class MedicalReportForm(forms.ModelForm):
    class Meta:
        model = MedicalReport
        fields = ['patient', 'doctor', 'report_type', 'sending_type', 'diagnosis', 'prescription', 'status']
        labels = {
            'patient': '🧑 Patient Name',
            'doctor': '👨‍⚕️ Consulting Doctor',
            'report_type': '📑 Report Type / Category',
            'sending_type': '📤 Delivery & Sending Channel (Email / WhatsApp)',
            'diagnosis': '📋 Diagnosis & Findings',
            'prescription': '💊 Prescribed Medication & Dosage',
            'status': '📊 Medical Health Status',
        }
        widgets = {
            'patient': forms.Select(attrs={'class': 'form-control'}),
            'doctor': forms.Select(attrs={'class': 'form-control'}),
            'report_type': forms.Select(attrs={'class': 'form-control'}),
            'sending_type': forms.Select(attrs={'class': 'form-control'}),
            'diagnosis': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Enter diagnosis details & medical observations...'}),
            'prescription': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Prescribed medicines, dosage, & instructions...'}),
            'status': forms.Select(attrs={'class': 'form-control'}),
        }

