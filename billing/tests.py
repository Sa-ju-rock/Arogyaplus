from django.test import TestCase
from django.urls import reverse
from datetime import date
from doctors.models import Doctor
from patients.models import Patient
from billing.models import Billing

class BillingModelAndViewsTest(TestCase):
    def setUp(self):
        self.doctor = Doctor.objects.create(name="Dr. Roy", specialization="Orthopedic", phone="9990001112", email="roy@arogyaplus.com")
        self.patient = Patient.objects.create(name="Karan Malhotra", age=40, gender="Male")
        self.bill = Billing.objects.create(
            patient=self.patient,
            doctor=self.doctor,
            amount=1500.50,
            payment_status="Paid",
            payment_date=date.today()
        )

    def test_billing_model(self):
        self.assertEqual(str(self.bill), "Karan Malhotra - ₹1500.5")
        self.assertEqual(self.bill.get_patient_display_name(), "Karan Malhotra")

    def test_bill_list_view(self):
        response = self.client.get(reverse('bill_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "1500.50")

    def test_add_bill_view(self):
        response = self.client.post(reverse('add_bill'), {
            'patient': self.patient.pk,
            'doctor': self.doctor.pk,
            'amount': 750.00,
            'payment_status': 'Pending',
            'payment_date': date.today().strftime('%Y-%m-%d')
        })
        self.assertEqual(response.status_code, 302)
        self.assertTrue(Billing.objects.filter(amount=750.00).exists())
