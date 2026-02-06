# reports/models.py
# class Report(models.Model):
#     STATUS_CHOICES = [
#         ("pending", "Pending"),
#         ("downloadable", "Downloadable")
#     ]

#     patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
#     uploaded_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name="uploads")
#     approved_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name="approvals")

#     test_name = models.CharField(max_length=200)
#     file = models.FileField(upload_to="reports/")
#     is_critical = models.BooleanField(default=False)

#     status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="pending")
#     uploaded_at = models.DateTimeField(auto_now_add=True)
#     verified_at = models.DateTimeField(null=True, blank=True)


from django.db import models
from accounts.models import Patient, User

class Report(models.Model):
    STATUS_CHOICES = [
        ("pending", "Pending"),
        ("downloadable", "Downloadable"),
    ]

    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    uploaded_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name="uploads")
    approved_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)

    test_name = models.CharField(max_length=200)
    file = models.FileField(upload_to="reports/")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="pending")

    uploaded_at = models.DateTimeField(auto_now_add=True)
    verified_at = models.DateTimeField(null=True, blank=True)
