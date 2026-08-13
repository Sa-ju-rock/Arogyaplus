from django.db import models
from doctors.models import Doctor
from patients.models import Patient

class Appointment(models.Model):
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Confirmed', 'Confirmed'),
        ('Completed', 'Completed'),
        ('Cancelled', 'Cancelled'),
    ]

    QUEUE_STATUS_CHOICES = [
        ('Waiting', 'Waiting in Queue'),
        ('In Consultation', 'In Consultation'),
        ('Completed', 'Completed'),
        ('Cancelled', 'Cancelled'),
    ]

    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE)
    appointment_date = models.DateField()
    appointment_time = models.TimeField()
    token_number = models.IntegerField(default=1, help_text="Sequential Queue Token Line Number")
    queue_status = models.CharField(max_length=30, choices=QUEUE_STATUS_CHOICES, default="Waiting")
    status = models.CharField(max_length=30, choices=STATUS_CHOICES, default="Pending")

    def save(self, *args, **kwargs):
        if not self.pk:
            # Auto-assign sequential token number for doctor on specific date
            existing_count = Appointment.objects.filter(
                doctor=self.doctor,
                appointment_date=self.appointment_date
            ).count()
            self.token_number = existing_count + 1
        super().save(*args, **kwargs)

    def __str__(self):
        return f"Token #{self.token_number}: {self.patient.name} with Dr. {self.doctor.name}"