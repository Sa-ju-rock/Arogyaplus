from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User
from doctors.models import Doctor
from patients.models import Patient, MedicalReport

class PatientModelTest(TestCase):
    def setUp(self):
        self.doctor = Doctor.objects.create(
            name="Mehta",
            specialization="General Physician",
            phone="9998887770",
            email="mehta@arogyaplus.com"
        )
        self.patient = Patient.objects.create(
            name="Rahul Sharma",
            age=32,
            gender="Male",
            phone="9876543210",
            disease="Fever & Cough",
            assigned_doctor=self.doctor
        )

    def test_patient_creation(self):
        self.assertEqual(str(self.patient), "Rahul Sharma (Fever & Cough)")
        self.assertEqual(self.patient.get_doctor_display(), "Dr. Mehta")

    def test_medical_report_creation(self):
        report = MedicalReport.objects.create(
            patient=self.patient,
            doctor=self.doctor,
            report_type="Blood Test",
            diagnosis="High WBC count",
            prescription="Paracetamol 500mg",
            status="Normal"
        )
        self.assertEqual(str(report), f"Blood Test for {self.patient.name} ({report.report_date})")

class PatientViewsTest(TestCase):
    def setUp(self):
        self.doctor = Doctor.objects.create(
            name="Gupta",
            specialization="Pediatrician",
            phone="8887776665",
            email="gupta@arogyaplus.com"
        )
        self.patient = Patient.objects.create(
            name="Ananya Verma",
            age=10,
            gender="Female",
            phone="7776665554",
            disease="Flu",
            assigned_doctor=self.doctor
        )

    def test_patient_list_view(self):
        response = self.client.get(reverse('patient_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Ananya Verma")

    def test_add_patient_view(self):
        response = self.client.post(reverse('add_patient'), {
            'name': 'Vikram Singh',
            'age': 45,
            'gender': 'Male',
            'phone': '6665554443',
            'disease': 'Hypertension',
            'assigned_doctor': self.doctor.pk
        })
        self.assertEqual(response.status_code, 302)
        self.assertTrue(Patient.objects.filter(name='Vikram Singh').exists())

    def test_report_views(self):
        report = MedicalReport.objects.create(
            patient=self.patient,
            doctor=self.doctor,
            report_type="Prescription",
            diagnosis="Seasonal Flu",
            prescription="Rest and hydration",
            status="Normal"
        )
        response = self.client.get(reverse('report_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Ananya Verma")

        detail_resp = self.client.get(reverse('view_report_detail', args=[report.pk]))
        self.assertEqual(detail_resp.status_code, 200)
        self.assertContains(detail_resp, "Seasonal Flu")
