from django.shortcuts import render, redirect, get_object_or_404
from .models import Appointment
from .forms import AppointmentForm
from doctors.models import Doctor
from patients.models import Patient

def appointment_list(request):
    appointments = Appointment.objects.select_related('patient', 'doctor').all().order_by('appointment_date', 'token_number')
    return render(request, "appointments/appointment_list.html", {"appointments": appointments})

def live_queue(request):
    doctors = Doctor.objects.all()
    queue_data = []

    for doc in doctors:
        doc_appointments = Appointment.objects.filter(doctor=doc).select_related('patient').order_by('token_number')
        current_consulting = doc_appointments.filter(queue_status='In Consultation').first()
        waiting_count = doc_appointments.filter(queue_status='Waiting').count()

        queue_data.append({
            "doctor": doc,
            "appointments": doc_appointments,
            "current_consulting": current_consulting,
            "waiting_count": waiting_count,
        })

    return render(request, "appointments/live_queue.html", {"queue_data": queue_data})

def update_queue_status(request, pk, status_code):
    appointment = get_object_or_404(Appointment, pk=pk)
    status_map = {
        'next': 'In Consultation',
        'complete': 'Completed',
        'wait': 'Waiting',
        'cancel': 'Cancelled',
    }
    if status_code in status_map:
        appointment.queue_status = status_map[status_code]
        if status_code == 'complete':
            appointment.status = 'Completed'
        appointment.save()
    return redirect("live_queue")

def add_appointment(request):
    initial_data = {}
    if request.user.is_authenticated and hasattr(request.user, 'patient_profile'):
        initial_data['custom_patient_name'] = request.user.patient_profile.name
        initial_data['patient'] = request.user.patient_profile

    if request.method == "POST":
        form = AppointmentForm(request.POST)
        if form.is_valid():
            appointment = form.save(commit=False)

            # Default status fields if omitted
            if not appointment.queue_status:
                appointment.queue_status = 'Waiting'
            if not appointment.status:
                appointment.status = 'Pending'

            # 1. Process Patient
            if not appointment.patient_id:
                typed_name = form.cleaned_data.get('custom_patient_name', '').strip()
                if request.user.is_authenticated and hasattr(request.user, 'patient_profile'):
                    user_pat = request.user.patient_profile
                    if not typed_name or typed_name.lower() == user_pat.name.lower():
                        appointment.patient = user_pat
                    else:
                        pat, _ = Patient.objects.get_or_create(
                            name=typed_name,
                            defaults={'age': 30, 'gender': 'Male', 'disease': 'General Consultation'}
                        )
                        appointment.patient = pat
                elif typed_name:
                    pat, _ = Patient.objects.get_or_create(
                        name=typed_name,
                        defaults={'age': 30, 'gender': 'Male', 'disease': 'General Consultation'}
                    )
                    appointment.patient = pat

            # 2. Process Doctor
            if not appointment.doctor_id:
                doc_name_str = form.cleaned_data.get('custom_doctor_name', '').strip()
                if doc_name_str:
                    d = Doctor.objects.filter(name__iexact=doc_name_str).first()
                    if not d:
                        slug = doc_name_str.lower().replace(' ', '.').replace('dr.', '').strip('.')
                        d = Doctor.objects.create(
                            name=doc_name_str,
                            specialization='General Physician',
                            phone='9876543210',
                            email=f"{slug}@arogyaplus.com"
                        )
                    appointment.doctor = d

            # Save to Database
            appointment.save()

            if request.user.is_authenticated and not request.user.is_staff:
                return redirect("patient_dashboard")
            return redirect("appointment_list")
    else:
        form = AppointmentForm(initial=initial_data)

    all_patients = Patient.objects.all()
    all_doctors = Doctor.objects.all()

    return render(request, "appointments/appointment_form.html", {
        "form": form,
        "title": "Book Appointment" if (request.user.is_authenticated and not request.user.is_staff) else "Book New Appointment (Auto-Token Assign)",
        "all_patients": all_patients,
        "all_doctors": all_doctors,
    })

def edit_appointment(request, pk):
    appointment = get_object_or_404(Appointment, pk=pk)
    if request.method == "POST":
        form = AppointmentForm(request.POST, instance=appointment)
        if form.is_valid():
            app = form.save(commit=False)

            if not app.patient_id and form.cleaned_data.get('custom_patient_name'):
                name_str = form.cleaned_data['custom_patient_name'].strip()
                pat, _ = Patient.objects.get_or_create(
                    name=name_str,
                    defaults={'age': 30, 'gender': 'Male', 'disease': 'General Consultation'}
                )
                app.patient = pat

            if not app.doctor_id and form.cleaned_data.get('custom_doctor_name'):
                doc_name_str = form.cleaned_data['custom_doctor_name'].strip()
                d = Doctor.objects.filter(name__iexact=doc_name_str).first()
                if not d:
                    slug = doc_name_str.lower().replace(' ', '.').replace('dr.', '').strip('.')
                    d = Doctor.objects.create(
                        name=doc_name_str,
                        specialization='General Physician',
                        phone='9876543210',
                        email=f"{slug}@arogyaplus.com"
                    )
                app.doctor = d

            app.save()
            return redirect("appointment_list")
    else:
        form = AppointmentForm(instance=appointment)

    all_patients = Patient.objects.all()
    all_doctors = Doctor.objects.all()

    return render(request, "appointments/appointment_form.html", {
        "form": form,
        "title": "Edit Appointment & Token Details",
        "all_patients": all_patients,
        "all_doctors": all_doctors,
    })

def delete_appointment(request, pk):
    appointment = get_object_or_404(Appointment, pk=pk)
    appointment.delete()
    return redirect("appointment_list")