# reports/views.py
# from rest_framework import generics, permissions
# from .models import Report
# from .serializers import ReportSerializer
# from rest_framework.response import Response
# from rest_framework import status
# from django.utils import timezone

# class UploadReportView(generics.CreateAPIView):
#     queryset = Report.objects.all()
#     serializer_class = ReportSerializer
#     permission_classes = [permissions.IsAuthenticated]

#     def perform_create(self, serializer):
#         # only lab_technician can upload
#         if self.request.user.role != "lab_technician":
#             raise PermissionError("Only lab technicians can upload")
#         serializer.save(uploaded_by=self.request.user, status="pending")

# class MarkReportDownloadableView(generics.UpdateAPIView):
#     queryset = Report.objects.all()
#     serializer_class = ReportSerializer
#     permission_classes = [permissions.IsAuthenticated]
#     http_method_names = ["post"]

#     def post(self, request, *args, **kwargs):
#         # Only doctors or admin can mark downloadable
#         if request.user.role not in ("doctor","admin"):
#             return Response({"detail":"not allowed"}, status=status.HTTP_403_FORBIDDEN)
#         report = self.get_object()
#         if report.status != "pending":
#             return Response({"detail":"report not pending"}, status=status.HTTP_400_BAD_REQUEST)
#         report.status = "downloadable"
#         report.verified_at = timezone.now()
#         report.approved_by = request.user
#         report.save()
#         return Response({"detail":"report marked downloadable"}, status=status.HTTP_200_OK)

# class PatientReportsListView(generics.ListAPIView):
#     serializer_class = ReportSerializer
#     permission_classes = [permissions.IsAuthenticated]

#     def get_queryset(self):
#         # patient sees only own reports
#         if self.request.user.role == "patient":
#             return Report.objects.filter(patient__user=self.request.user).order_by("-uploaded_at")
#         # doctors: see reports of their patients - simple logic: show all (improve later)
#         if self.request.user.role == "doctor":
#             return Report.objects.all().order_by("-uploaded_at")
#         return Report.objects.none()


from rest_framework import generics, permissions
from rest_framework.exceptions import PermissionDenied
from django.utils import timezone
from .models import Report
from .serializers import ReportSerializer

class UploadReportView(generics.CreateAPIView):
    serializer_class = ReportSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        if self.request.user.role != "lab_technician":
            raise PermissionDenied("Only lab technician allowed")
        serializer.save(uploaded_by=self.request.user)


class ApproveReportView(generics.UpdateAPIView):
    queryset = Report.objects.all()
    serializer_class = ReportSerializer
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, *args, **kwargs):
        report = self.get_object()
        if request.user.role not in ("doctor", "admin"):
            raise PermissionDenied("Not allowed")

        report.status = "downloadable"
        report.verified_at = timezone.now()
        report.approved_by = request.user
        report.save()
        return Response({"status": "approved"})


class PatientReportsView(generics.ListAPIView):
    serializer_class = ReportSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Report.objects.filter(patient__user=self.request.user)
