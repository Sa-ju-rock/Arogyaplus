from django.test import TestCase
from django.urls import reverse
from datetime import date, time
from doctors.models import Doctor
from patients.models import Patient
from appointments.models import Appointment

class AppointmentModelAndQueueTest(TestCase):
    def setUp(self):
        self.doctor = Doctor.objects.create(
            name="Priya Nair",
            specialization="Cardiologist",
            phone="9876543210",
            email="priya.nair@arogyaplus.com"
        )
        self.patient1 = Patient.objects.create(name="Amit Kumar", age=30, gender="Male")
        self.patient2 = Patient.objects.create(name="Sonia Roy", age=28, gender="Female")

    def test_auto_token_assignment(self):
        app1 = Appointment.objects.create(
            patient=self.patient1,
            doctor=self.doctor,
            appointment_date=date.today(),
            appointment_time=time(10, 0)
        )
        app2 = Appointment.objects.create(
            patient=self.patient2,
            doctor=self.doctor,
            appointment_date=date.today(),
            appointment_time=time(10, 15)
        )
        self.assertEqual(app1.token_number, 1)
        self.assertEqual(app2.token_number, 2)
        self.assertEqual(str(app1), "Token #1: Amit Kumar with Dr. Priya Nair")

    def test_live_queue_and_status_update(self):
        app = Appointment.objects.create(
            patient=self.patient1,
            doctor=self.doctor,
            appointment_date=date.today(),
            appointment_time=time(10, 0)
        )
        response = self.client.get(reverse('live_queue'))
        self.assertEqual(response.status_code, 200)

        # Update queue status to 'next' (In Consultation)
        update_resp = self.client.get(reverse('update_queue_status', args=[app.pk, 'next']))
        self.assertEqual(update_resp.status_code, 302)
        app.refresh_from_db()
        self.assertEqual(app.queue_status, 'In Consultation')

        # Update queue status to 'complete' (Completed)
        complete_resp = self.client.get(reverse('update_queue_status', args=[app.pk, 'complete']))
        self.assertEqual(complete_resp.status_code, 302)
        app.refresh_from_db()
        self.assertEqual(app.queue_status, 'Completed')
        self.assertEqual(app.status, 'Completed')
