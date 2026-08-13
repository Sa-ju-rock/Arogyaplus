from django import forms
from .models import Billing

class BillingForm(forms.ModelForm):
    class Meta:
        model = Billing
        fields = ['patient', 'patient_name', 'doctor', 'doctor_name', 'payment_date', 'billing_time', 'medicines_list', 'amount', 'payment_status']
        labels = {
            'patient': '🧑 Registered Patient',
            'patient_name': '✍️ Patient Name (If unlisted)',
            'doctor': '👨‍⚕️ Hospital Doctor',
            'doctor_name': '✍️ Doctor Name (If unlisted)',
            'payment_date': '📅 Date of Bill',
            'billing_time': '🕒 Time of Bill',
            'medicines_list': '💊 Medicines & Charges (JSON array of items)',
            'amount': '💰 Grand Total (₹)',
            'payment_status': '💳 Payment Status',
        }
        widgets = {
            'patient': forms.Select(attrs={'class': 'form-control'}),
            'patient_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Patient Full Name'}),
            'doctor': forms.Select(attrs={'class': 'form-control'}),
            'doctor_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Doctor Name'}),
            'payment_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'billing_time': forms.TimeInput(attrs={'class': 'form-control', 'type': 'time'}),
            'medicines_list': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': '[{"name": "Paracetamol 500mg", "count": 2, "price": 25.00}]'}),
            'amount': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'placeholder': 'Auto-calculated from medicines'}),
            'payment_status': forms.Select(attrs={'class': 'form-control'}),
        }

