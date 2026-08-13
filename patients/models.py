from django.db import models
from django.contrib.auth.models import User
from doctors.models import Doctor

class Patient(models.Model):
    GENDER_CHOICES = [
        ('Male', 'Male'),
        ('Female', 'Female'),
        ('Other', 'Other'),
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=True, related_name='patient_profile')
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    gender = models.CharField(max_length=20, choices=GENDER_CHOICES, default='Male')
    phone = models.CharField(max_length=15, blank=True, null=True)
    disease = models.CharField(max_length=200, blank=True)
    doctor = models.CharField(max_length=100, blank=True, help_text="Legacy doctor name")
    assigned_doctor = models.ForeignKey(Doctor, on_delete=models.SET_NULL, null=True, blank=True, related_name='patients')

    def get_doctor_display(self):
        if self.assigned_doctor:
            return f"Dr. {self.assigned_doctor.name}"
        return self.doctor or "Unassigned"

    def __str__(self):
        return f"{self.name} ({self.disease})"


class MedicalReport(models.Model):
    REPORT_TYPES = [
        ('Blood Test', '🩸 Blood Test & CBC'),
        ('X-Ray / Scan', '🩻 X-Ray & Radiology Scan'),
        ('MRI Scan', '🧠 MRI Scan Report'),
        ('ECG / Cardiac', '🫀 ECG & Cardiac Report'),
        ('Urine Test', '🧪 Urine Analysis Report'),
        ('Prescription', '💊 Prescription & Medicine'),
        ('General Checkup', '📋 General Diagnosis Report'),
    ]

    STATUS_CHOICES = [
        ('Normal', 'Normal'),
        ('Attention Needed', 'Attention Needed'),
        ('Critical', 'Critical'),
    ]

    SENDING_TYPES = [
        ('Email', '📧 Email Dispatch'),
        ('WhatsApp', '💬 WhatsApp Notification'),
        ('Email & WhatsApp', '📧 & 💬 Both Email & WhatsApp'),
    ]

    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='reports')
    doctor = models.ForeignKey(Doctor, on_delete=models.SET_NULL, null=True, blank=True)
    report_type = models.CharField(max_length=50, choices=REPORT_TYPES, default='General Checkup')
    sending_type = models.CharField(max_length=50, choices=SENDING_TYPES, default='Email')
    dispatch_status = models.CharField(max_length=100, default='Pending Dispatch')
    diagnosis = models.TextField()
    prescription = models.TextField(blank=True)
    report_date = models.DateField(auto_now_add=True)
    status = models.CharField(max_length=30, choices=STATUS_CHOICES, default="Normal")

    def __str__(self):
        return f"{self.report_type} for {self.patient.name} ({self.report_date})"