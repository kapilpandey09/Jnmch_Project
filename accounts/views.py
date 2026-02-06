from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth import get_user_model

User = get_user_model()

class StaffTokenObtainPairView(TokenObtainPairView):
    def post(self, request, *args, **kwargs):
        username = request.data.get("username")
        try:
            user = User.objects.get(username=username)
        except User.DoesNotExist:
            return Response({"detail": "Invalid user"}, status=401)

        if user.role not in ("doctor", "lab_technician", "admin"):
            return Response({"detail": "Forbidden"}, status=403)

        return super().post(request, *args, **kwargs)
