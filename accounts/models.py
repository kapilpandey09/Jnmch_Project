# accounts/models.py
from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    ROLE_CHOICES = [
        ("patient", "Patient"),
        ("doctor", "Doctor"),
        ("lab_technician", "Lab Technician"),
        ("admin", "Admin"),
    ]

    role = models.CharField(max_length=20, choices=ROLE_CHOICES)
    phone = models.CharField(max_length=20, blank=True, null=True)
    aadhaar_token = models.BinaryField(blank=True, null=True)
    uhid = models.CharField(max_length=128, blank=True, null=True)

class Patient(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    registration_id = models.CharField(max_length=64, unique=True)
    dob = models.DateField(null=True, blank=True)
    gender = models.CharField(max_length=10)

class Doctor(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    doctor_reg_no = models.CharField(max_length=64)
    specialization = models.CharField(max_length=128)

class LabTechnician(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    employee_id = models.CharField(max_length=64)
    lab_section = models.CharField(max_length=128)
