from django.urls import path
from . import views

urlpatterns = [
    path("", views.patient_list, name="patient_list"),
    path("add/", views.add_patient, name="add_patient"),
    path("edit/<int:pk>/", views.edit_patient, name="edit_patient"),
    path("delete/<int:pk>/", views.delete_patient, name="delete_patient"),

    # Reports URLs
    path("reports/", views.report_list, name="report_list"),
    path("reports/add/", views.add_report, name="add_report"),
    path("reports/<int:pk>/", views.view_report_detail, name="view_report_detail"),
    path("reports/<int:pk>/send/<str:channel>/", views.send_report_dispatch, name="send_report_dispatch"),
    path("reports/delete/<int:pk>/", views.delete_report, name="delete_report"),
]