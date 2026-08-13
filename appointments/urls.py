from django.urls import path
from . import views

urlpatterns = [
    path("", views.appointment_list, name="appointment_list"),
    path("queue/", views.live_queue, name="live_queue"),
    path("queue/status/<int:pk>/<str:status_code>/", views.update_queue_status, name="update_queue_status"),
    path("add/", views.add_appointment, name="add_appointment"),
    path("edit/<int:pk>/", views.edit_appointment, name="edit_appointment"),
    path("delete/<int:pk>/", views.delete_appointment, name="delete_appointment"),
]