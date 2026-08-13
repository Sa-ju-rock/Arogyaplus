from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User
from doctors.models import Doctor
from patients.models import Patient

class DashboardsAndMediGenieTest(TestCase):
    def setUp(self):
        self.staff_user = User.objects.create_superuser('admin', 'admin@arogyaplus.com', 'adminpass123')
        self.patient_user = User.objects.create_user('patient1', 'patient1@arogyaplus.com', 'userpass123')
        self.patient_profile = Patient.objects.create(user=self.patient_user, name="Patient One", age=25, gender="Female")
        self.doctor = Doctor.objects.create(name="Dr. Smith", specialization="Cardiologist", phone="123456", email="smith@arogyaplus.com")

    def test_login_and_home_redirection(self):
        # Staff user login
        self.client.login(username='admin', password='adminpass123')
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Good")

    def test_patient_dashboard_view(self):
        self.client.login(username='patient1', password='userpass123')
        response = self.client.get(reverse('patient_dashboard'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Patient One")

    def test_medigenie_symptom_checker(self):
        response = self.client.post(reverse('medigenie'), {
            'symptoms': 'severe chest pain and shortness of breath'
        })
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Cardiologist")
        self.assertContains(response, "High (Urgent Attention)")
