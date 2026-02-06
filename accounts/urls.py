# accounts/urls.py
from django.urls import path
from . import frontend_views
from . import views
from .views import StaffTokenObtainPairView


# urlpatterns = [
#     # path("staff-login/", frontend_views.staff_login, name="staff_login"),
#     # path("patient-request-otp/", frontend_views.patient_request_otp, name="patient_request_otp"),
#     # path("patient-verify-otp/", frontend_views.patient_verify_otp, name="patient_verify_otp"),
#     # path("patient-dashboard/", frontend_views.patient_dashboard, name="patient_dashboard"),
#     # path("staff_token/", views.StaffTokenObtainPairView.as_view(), name="staff_token_obtain_pair"),

urlpatterns = [
    path("/", StaffTokenObtainPairView.as_view()),
]


