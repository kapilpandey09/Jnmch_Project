# accounts/frontend_views.py
from django.shortcuts import render

def staff_login(request):
    return render(request, 'accounts/staff_login.html')

def patient_request_otp(request):
    return render(request, 'accounts/patient_request_otp.html')

def patient_verify_otp(request):
    return render(request, 'accounts/patient_verify_otp.html')

def patient_dashboard(request):
    return render(request, 'accounts/patient_dashboard.html')
