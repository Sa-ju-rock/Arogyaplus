from django.test import TestCase
from django.urls import reverse
from doctors.models import Doctor

class DoctorModelTest(TestCase):
    def setUp(self):
        self.doctor = Doctor.objects.create(
            name="Dr. Sarah Jenkins",
            specialization="Cardiologist",
            phone="9876543210",
            email="sarah.j@arogyaplus.com"
        )

    def test_doctor_creation(self):
        self.assertEqual(str(self.doctor), "Dr. Sarah Jenkins")
        self.assertEqual(self.doctor.specialization, "Cardiologist")

class DoctorViewsTest(TestCase):
    def setUp(self):
        self.doctor = Doctor.objects.create(
            name="Dr. John Doe",
            specialization="Neurologist",
            phone="1234567890",
            email="john.doe@arogyaplus.com"
        )

    def test_doctor_list_view(self):
        response = self.client.get(reverse('doctor_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Dr. John Doe")

    def test_add_doctor_view(self):
        response = self.client.post(reverse('add_doctor'), {
            'name': 'Dr. Alice Smith',
            'specialization': 'Dermatologist',
            'phone': '5551234567',
            'email': 'alice.smith@arogyaplus.com'
        })
        self.assertEqual(response.status_code, 302)
        self.assertTrue(Doctor.objects.filter(name='Dr. Alice Smith').exists())

    def test_edit_doctor_view(self):
        response = self.client.post(reverse('edit_doctor', args=[self.doctor.pk]), {
            'name': 'Dr. John Doe Updated',
            'specialization': 'Neurologist Specialist',
            'phone': '1234567890',
            'email': 'john.doe@arogyaplus.com'
        })
        self.assertEqual(response.status_code, 302)
        self.doctor.refresh_from_db()
        self.assertEqual(self.doctor.name, 'Dr. John Doe Updated')

    def test_delete_doctor_view(self):
        response = self.client.post(reverse('delete_doctor', args=[self.doctor.pk]))
        self.assertEqual(response.status_code, 302)
        self.assertFalse(Doctor.objects.filter(pk=self.doctor.pk).exists())
