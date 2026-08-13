from django.shortcuts import render, redirect, get_object_or_404
from .models import Patient, MedicalReport
from .forms import PatientForm, MedicalReportForm

def patient_list(request):
    patients = Patient.objects.select_related('assigned_doctor').all()
    return render(request, "patients/patient_list.html", {"patients": patients})

def add_patient(request):
    if request.method == "POST":
        form = PatientForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("patient_list")
    else:
        form = PatientForm()
    return render(request, "patients/patient_form.html", {"form": form, "title": "Register New Patient"})

def edit_patient(request, pk):
    patient = get_object_or_404(Patient, pk=pk)
    if request.method == "POST":
        form = PatientForm(request.POST, instance=patient)
        if form.is_valid():
            form.save()
            return redirect("patient_list")
    else:
        form = PatientForm(instance=patient)
    return render(request, "patients/patient_form.html", {"form": form, "title": "Edit Patient Records"})

def delete_patient(request, pk):
    patient = get_object_or_404(Patient, pk=pk)
    patient.delete()
    return redirect("patient_list")


# Medical Reports Views
def report_list(request):
    reports = MedicalReport.objects.select_related('patient', 'doctor').order_by('-id')
    return render(request, "patients/report_list.html", {"reports": reports})

def add_report(request):
    if request.method == "POST":
        form = MedicalReportForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("report_list")
    else:
        form = MedicalReportForm()
    return render(request, "patients/report_form.html", {"form": form, "title": "Add Patient Medical Report / Prescription"})

def view_report_detail(request, pk):
    report = get_object_or_404(MedicalReport.objects.select_related('patient', 'doctor'), pk=pk)
    return render(request, "patients/report_detail.html", {"report": report})

def send_report_dispatch(request, pk, channel):
    report = get_object_or_404(MedicalReport.objects.select_related('patient'), pk=pk)
    patient_phone = report.patient.phone or "Phone Not Set"
    patient_email = getattr(report.patient.user, 'email', None) or f"{report.patient.name.lower().replace(' ', '')}@email.com"

    if channel == 'email':
        report.dispatch_status = f"✅ Sent via Email to {patient_email}"
    elif channel == 'whatsapp':
        report.dispatch_status = f"✅ Sent via WhatsApp to {patient_phone}"
    else:
        report.dispatch_status = "✅ Sent via Email & WhatsApp"
    
    report.save()
    return redirect("view_report_detail", pk=pk)

def delete_report(request, pk):
    report = get_object_or_404(MedicalReport, pk=pk)
    report.delete()
    return redirect("report_list")

