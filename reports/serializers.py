# reports/serializers.py
# from rest_framework import serializers
# from .models import Report

# class ReportSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = Report
#         fields = ["report_id","patient","uploaded_by","test_name","file","is_critical","visibility","status","uploaded_at","verified_at"]
#         read_only_fields = ["uploaded_by","status","uploaded_at","verified_at"]



from rest_framework import serializers
from .models import Report

class ReportSerializer(serializers.ModelSerializer):
    class Meta:
        model = Report
        fields = "__all__"
        read_only_fields = ("uploaded_by", "status", "uploaded_at")
