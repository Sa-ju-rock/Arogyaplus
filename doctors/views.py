from django.shortcuts import render, redirect, get_object_or_404
from .models import Doctor
from .forms import DoctorForm

def doctor_list(request):
    doctors = Doctor.objects.all()
    return render(request, "doctors/doctor_list.html", {"doctors": doctors})

def add_doctor(request):
    if request.method == "POST":
        form = DoctorForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("doctor_list")
    else:
        form = DoctorForm()
    return render(request, "doctors/doctor_form.html", {"form": form, "title": "Add New Doctor"})

def edit_doctor(request, pk):
    doctor = get_object_or_404(Doctor, pk=pk)
    if request.method == "POST":
        form = DoctorForm(request.POST, instance=doctor)
        if form.is_valid():
            form.save()
            return redirect("doctor_list")
    else:
        form = DoctorForm(instance=doctor)
    return render(request, "doctors/doctor_form.html", {"form": form, "title": "Edit Doctor Details"})

def toggle_doctor_availability(request, pk):
    doctor = get_object_or_404(Doctor, pk=pk)
    if doctor.availability_status == 'Available':
        doctor.availability_status = 'Unavailable'
        doctor.is_available = False
    else:
        doctor.availability_status = 'Available'
        doctor.is_available = True
    doctor.save()
    return redirect(request.META.get('HTTP_REFERER', 'doctor_list'))

def delete_doctor(request, pk):
    doctor = get_object_or_404(Doctor, pk=pk)
    doctor.delete()
    return redirect("doctor_list")

