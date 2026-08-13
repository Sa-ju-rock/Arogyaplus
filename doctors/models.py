from django.db import models

class Doctor(models.Model):
    AVAILABILITY_CHOICES = [
        ('Available', '🟢 Available / On Duty'),
        ('Unavailable', '🔴 Unavailable / Off Duty'),
        ('In Surgery', '🟡 In Surgery / Busy'),
        ('On Leave', '⚪ On Leave'),
    ]

    name = models.CharField(max_length=100)
    specialization = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    email = models.EmailField(unique=True)
    available_timings = models.CharField(
        max_length=150,
        default="09:00 AM - 01:00 PM, 04:00 PM - 08:00 PM",
        help_text="Custom timing schedule (e.g. 09:00 AM - 01:00 PM)"
    )
    is_available = models.BooleanField(default=True, help_text="Currently available for appointments")
    availability_status = models.CharField(
        max_length=30,
        choices=AVAILABILITY_CHOICES,
        default='Available'
    )

    def __str__(self):
        return f"Dr. {self.name} ({self.specialization})"