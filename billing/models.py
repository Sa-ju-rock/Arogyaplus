import json
from django.db import models
from patients.models import Patient
from doctors.models import Doctor

class Billing(models.Model):
    STATUS_CHOICES = [
        ("Paid", "Paid"),
        ("Pending", "Pending"),
        ("Overdue", "Overdue"),
    ]

    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name="bills", null=True, blank=True)
    patient_name = models.CharField(max_length=100, blank=True)
    doctor = models.ForeignKey(Doctor, on_delete=models.SET_NULL, null=True, blank=True)
    doctor_name = models.CharField(max_length=100, blank=True)
    payment_date = models.DateField()
    billing_time = models.TimeField(default="10:30:00")
    medicines_list = models.TextField(
        blank=True,
        default='[{"name": "Paracetamol 500mg", "count": 2, "price": 25.00}, {"name": "Amoxicillin 500mg", "count": 1, "price": 120.00}, {"name": "Vitamin C Tablets", "count": 1, "price": 80.00}]',
        help_text="JSON string of medicine items: [{'name': 'Med', 'count': 2, 'price': 50}]"
    )
    amount = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    payment_status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="Pending")

    def get_patient_display_name(self):
        return self.patient.name if self.patient else (self.patient_name or "General Patient")

    def get_doctor_display_name(self):
        return self.doctor.name if self.doctor else (self.doctor_name or "Hospital Physician")

    def get_parsed_medicines(self):
        try:
            items = json.loads(self.medicines_list) if self.medicines_list else []
            processed = []
            total_sum = 0
            for item in items:
                name = item.get("name", "Medicine")
                count = int(item.get("count", 1))
                price = float(item.get("price", 0.0))
                item_total = count * price
                total_sum += item_total
                processed.append({
                    "name": name,
                    "count": count,
                    "price": price,
                    "item_total": item_total,
                })
            return processed, total_sum
        except Exception:
            return [], float(self.amount or 0.0)

    def save(self, *args, **kwargs):
        parsed_items, calc_total = self.get_parsed_medicines()
        if calc_total > 0:
            self.amount = calc_total
        super().save(*args, **kwargs)

    def __str__(self):
        return f"Invoice #INV-{self.pk} - {self.get_patient_display_name()} - ₹{self.amount}"