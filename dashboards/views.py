from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from datetime import datetime

from doctors.models import Doctor
from patients.models import Patient, MedicalReport
from appointments.models import Appointment
from billing.models import Billing


def home(request):
    if not request.user.is_authenticated:
        return redirect("login_view")
    
    # If user is a Patient (not staff/admin), redirect to patient portal
    if not request.user.is_staff:
        return redirect("patient_dashboard")

    hour = datetime.now().hour
    if hour < 12:
        greeting = "Good Morning ☀️"
    elif hour < 17:
        greeting = "Good Afternoon 🌤️"
    else:
        greeting = "Good Evening 🌙"

    context = {
        "greeting": greeting,
        "doctor_count": Doctor.objects.count(),
        "patient_count": Patient.objects.count(),
        "appointment_count": Appointment.objects.count(),
        "billing_count": Billing.objects.count(),
        "recent_appointments": Appointment.objects.select_related('patient', 'doctor').order_by('-id')[:5],
    }

    return render(request, "dashboards/home.html", context)


# Patient Personal Portal
@login_required
def patient_dashboard(request):
    try:
        patient_profile = request.user.patient_profile
    except Patient.DoesNotExist:
        # If user has no patient profile (e.g. admin browsing portal), create or fallback
        patient_profile = Patient.objects.create(
            user=request.user,
            name=request.user.get_full_name() or request.user.username,
            age=30,
            gender='Male'
        )

    my_appointments = Appointment.objects.filter(patient=patient_profile).select_related('doctor').order_by('-appointment_date', '-token_number')
    my_reports = MedicalReport.objects.filter(patient=patient_profile).select_related('doctor').order_by('-id')
    my_bills = Billing.objects.filter(patient=patient_profile).select_related('doctor').order_by('-id')
    all_doctors = Doctor.objects.all()

    context = {
        "patient": patient_profile,
        "my_appointments": my_appointments,
        "my_reports": my_reports,
        "my_bills": my_bills,
        "all_doctors": all_doctors,
    }

    return render(request, "dashboards/patient_dashboard.html", context)


# Auth Views
def login_view(request):
    error_msg = None
    if request.user.is_authenticated:
        return redirect("home" if request.user.is_staff else "patient_dashboard")

    if request.method == "POST":
        u_name = request.POST.get("username", "").strip()
        p_word = request.POST.get("password", "").strip()

        user = authenticate(request, username=u_name, password=p_word)
        if user is not None:
            login(request, user)
            if user.is_staff:
                return redirect("home")
            return redirect("patient_dashboard")
        else:
            error_msg = "Invalid username or password. Please try again."

    return render(request, "dashboards/login.html", {"error_msg": error_msg})


def signup_view(request):
    error_msg = None
    if request.user.is_authenticated:
        return redirect("patient_dashboard")

    if request.method == "POST":
        u_name = request.POST.get("username", "").strip()
        p_word = request.POST.get("password", "").strip()
        f_name = request.POST.get("full_name", "").strip()
        email = request.POST.get("email", "").strip()
        age = request.POST.get("age", 25)
        gender = request.POST.get("gender", "Male")
        phone = request.POST.get("phone", "").strip()

        if User.objects.filter(username=u_name).exists():
            error_msg = "Username already taken. Please choose another."
        else:
            user = User.objects.create_user(username=u_name, password=p_word, email=email, first_name=f_name)
            Patient.objects.create(
                user=user,
                name=f_name or u_name,
                age=int(age) if age else 25,
                gender=gender,
                phone=phone,
            )
            login(request, user)
            return redirect("patient_dashboard")

    return render(request, "dashboards/signup.html", {"error_msg": error_msg})


def logout_view(request):
    logout(request)
    return redirect("login_view")


def medigenie(request):
    analysis_result = None
    user_symptoms = ""

    if request.method == "POST":
        user_symptoms = request.POST.get("symptoms", "").strip()
        selected_tags = request.POST.getlist("tags")
        
        combined_text = (user_symptoms + " " + " ".join(selected_tags)).lower()

        if combined_text.strip():
            recommended_spec = "General Physician"
            urgency = "Low"
            urgency_class = "badge-success"
            possible_conditions = []
            precautions = []

            if any(w in combined_text for w in ["chest pain", "breath", "heart", "palpitation", "cardiac"]):
                recommended_spec = "Cardiologist"
                urgency = "High (Urgent Attention)"
                urgency_class = "badge-danger"
                possible_conditions = ["Angina / Cardiac Stress", "Arrhythmia", "Hypertension Related Strain"]
                precautions = [
                    "Avoid strenuous physical activity immediately.",
                    "Keep patient calm and seated upright.",
                    "Seek immediate consultation with a Cardiologist or Emergency Care."
                ]
            elif any(w in combined_text for w in ["headache", "migraine", "dizziness", "brain", "seizure", "numbness"]):
                recommended_spec = "Neurologist"
                urgency = "Moderate to High"
                urgency_class = "badge-warning"
                possible_conditions = ["Migraine / Tension Headache", "Neurological Stress", "Vertigo"]
                precautions = [
                    "Rest in a quiet, dark room.",
                    "Ensure adequate hydration.",
                    "Avoid screen time and consult a Neurologist."
                ]
            elif any(w in combined_text for w in ["stomach", "gastric", "acid", "vomit", "nausea", "diarrhea", "abdomen"]):
                recommended_spec = "Gastroenterologist"
                urgency = "Moderate"
                urgency_class = "badge-warning"
                possible_conditions = ["Gastritis", "Acid Reflux (GERD)", "Food Intolerance / Gastroenteritis"]
                precautions = [
                    "Consume light, non-spicy foods (bland diet).",
                    "Drink ORS or electrolytes to prevent dehydration.",
                    "Avoid caffeine, alcohol, and oily food."
                ]
            elif any(w in combined_text for w in ["fever", "cough", "cold", "flu", "sore throat", "chills"]):
                recommended_spec = "General Physician"
                urgency = "Moderate"
                urgency_class = "badge-info"
                possible_conditions = ["Viral Fever", "Upper Respiratory Tract Infection", "Seasonal Flu"]
                precautions = [
                    "Monitor body temperature regularly.",
                    "Stay hydrated with warm fluids and take rest.",
                    "Consult a General Physician if fever stays above 101°F."
                ]
            elif any(w in combined_text for w in ["skin", "rash", "itching", "allergy", "spots"]):
                recommended_spec = "Dermatologist"
                urgency = "Low"
                urgency_class = "badge-success"
                possible_conditions = ["Allergic Dermatitis", "Eczema Flare-up", "Contact Hypersensitivity"]
                precautions = [
                    "Avoid scratching the affected skin area.",
                    "Use mild fragrance-free moisturizers.",
                    "Consult a Dermatologist for anti-allergy evaluation."
                ]
            else:
                recommended_spec = "General Physician"
                urgency = "Low to Moderate"
                urgency_class = "badge-info"
                possible_conditions = ["General Medical Symptoms Evaluation Required"]
                precautions = [
                    "Maintain proper rest and hydration.",
                    "Monitor symptoms for 24-48 hours.",
                    "Book an appointment with a General Physician for comprehensive checkup."
                ]

            matching_doctors = Doctor.objects.filter(specialization__icontains=recommended_spec)

            analysis_result = {
                "symptoms_analyzed": user_symptoms or ", ".join(selected_tags),
                "recommended_specialization": recommended_spec,
                "urgency": urgency,
                "urgency_class": urgency_class,
                "possible_conditions": possible_conditions,
                "precautions": precautions,
                "matching_doctors": matching_doctors,
            }

    common_tags = [
        "Fever 🤒", "Headache 🤕", "Cough & Cold 😷", "Chest Pain 💔", 
        "Stomach Pain 🤢", "Dizziness 💫", "Skin Rash 🧴", "Shortness of Breath 🫁"
    ]

    return render(request, "dashboards/medigenie.html", {
        "analysis_result": analysis_result,
        "user_symptoms": user_symptoms,
        "common_tags": common_tags,
    })