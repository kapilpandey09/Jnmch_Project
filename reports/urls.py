# reports/urls.py
# from django.urls import path
# from . import frontend_views

# urlpatterns = [
#     path("upload/", frontend_views.upload_report_page, name="upload_report"),
#     path("my-reports/", frontend_views.reports_list_page, name="my_reports"),
# ]


from django.urls import path
from .views import UploadReportView, ApproveReportView, PatientReportsView

urlpatterns = [
    path("upload/", UploadReportView.as_view()),
    path("approve/<int:pk>/", ApproveReportView.as_view()),
    path("my/", PatientReportsView.as_view()),
]
