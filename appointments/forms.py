from django import forms
from .models import Appointment
from patients.models import Patient
from doctors.models import Doctor

class AppointmentForm(forms.ModelForm):
    custom_patient_name = forms.CharField(
        required=False,
        label="✍️ Your Name / Patient Name",
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Type your name or patient name...',
            'list': 'patients_datalist'
        })
    )
    custom_doctor_name = forms.CharField(
        required=False,
        label="✍️ Doctor Name / Specialist",
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Type doctor name (e.g. Dr. Sharma)...',
            'list': 'doctors_datalist'
        })
    )

    class Meta:
        model = Appointment
        fields = ['patient', 'custom_patient_name', 'doctor', 'custom_doctor_name', 'appointment_date', 'appointment_time', 'token_number', 'queue_status', 'status']
        labels = {
            'patient': '🧑 Select Registered Patient',
            'doctor': '👨‍⚕️ Select Hospital Doctor',
            'appointment_date': '📅 Appointment Date',
            'appointment_time': '🕒 Preferred Time',
            'token_number': '🎟️ Sequence Token #',
            'queue_status': '🕒 Queue Line Status',
            'status': '📋 Appointment Status',
        }
        widgets = {
            'patient': forms.Select(attrs={'class': 'form-control'}),
            'doctor': forms.Select(attrs={'class': 'form-control'}),
            'appointment_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'appointment_time': forms.TimeInput(attrs={'class': 'form-control', 'type': 'time'}),
            'token_number': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Auto-generated if left empty'}),
            'queue_status': forms.Select(attrs={'class': 'form-control'}),
            'status': forms.Select(attrs={'class': 'form-control'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['patient'].required = False
        self.fields['patient'].empty_label = "-- Choose Registered Patient --"
        self.fields['doctor'].required = False
        self.fields['doctor'].empty_label = "-- Choose Hospital Doctor --"
        self.fields['token_number'].required = False
        self.fields['queue_status'].required = False
        self.fields['queue_status'].initial = 'Waiting'
        self.fields['status'].required = False
        self.fields['status'].initial = 'Pending'

    def clean(self):
        cleaned_data = super().clean()
        patient = cleaned_data.get('patient')
        custom_patient_name = cleaned_data.get('custom_patient_name')
        doctor = cleaned_data.get('doctor')
        custom_doctor_name = cleaned_data.get('custom_doctor_name')

        if not patient and not (custom_patient_name and custom_patient_name.strip()):
            raise forms.ValidationError("Please enter Patient Name.")

        if not doctor and not (custom_doctor_name and custom_doctor_name.strip()):
            raise forms.ValidationError("Please enter Doctor Name / Specialist.")

        return cleaned_data
