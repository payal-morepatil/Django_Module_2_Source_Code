from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("about/", views.about, name="about"),
    path("contact/", views.contact, name="contact"),
    path("employee/<int:employee_id>/", views.employee_details, name="employee_details"),
    path("employee/", views.employee_json, name="employee_json"),
]
