# reports/api_urls.py
from django.urls import path
from . import views

urlpatterns = [
    path("upload/", views.UploadReportView.as_view()),
    path("my-reports/", views.PatientReportsListView.as_view()),
    path("<int:pk>/mark-downloadable/", views.MarkReportDownloadableView.as_view()),
]
