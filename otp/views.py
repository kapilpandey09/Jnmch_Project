# otp/views.py
# from rest_framework.views import APIView
# from rest_framework.response import Response
# from rest_framework import status
# from django.utils import timezone
# from datetime import timedelta
# from .models import OTPSession
# from accounts.utils import aadhaar_tokenize, otp_hash, verify_otp_hash
# from accounts.models import User
# from django.conf import settings
# import random

# def send_sms_mock(phone, text):
#     # prints OTP for development test
#     print(f"[MOCK SMS to {phone}]: {text}")

# class RequestOTPView(APIView):
#     permission_classes = []  # open endpoint

#     def post(self, request):
#         aadhaar = request.data.get("aadhaar")
#         uhid = request.data.get("uhid")
#         phone = request.data.get("phone")
#         if not (aadhaar or uhid):
#             return Response({"error":"aadhaar or uhid required"}, status=400)

#         aadhaar_token = None
#         user = None
#         if aadhaar:
#             aadhaar_token = aadhaar_tokenize(aadhaar)
#             user = User.objects.filter(aadhaar_token=aadhaar_token).first()
#         else:
#             user = User.objects.filter(uhid=uhid).first()

#         otp = f"{random.randint(100000,999999)}"
#         hashed = otp_hash(otp)
#         expires = timezone.now() + timedelta(minutes=5)
#         session = OTPSession.objects.create(user=user, aadhaar_token=aadhaar_token, phone=phone, otp_hash=hashed, expires_at=expires)
#         # send otp
#         send_to = phone or (user.phone if user else None) or "unknown"
#         if settings.SMS_MOCK:
#             send_sms_mock(send_to, f"Your JNMCH OTP is: {otp}")
#         else:
#             # integrate with real SMS gateway here
#             pass
#         return Response({"session_id": str(session.id), "message":"OTP sent (mock)"})

# class VerifyOTPView(APIView):
#     permission_classes = []

#     def post(self, request):
#         session_id = request.data.get("session_id")
#         otp = request.data.get("otp")
#         if not session_id or not otp:
#             return Response({"error":"session_id and otp required"}, status=400)
#         try:
#             session = OTPSession.objects.get(id=session_id)
#         except OTPSession.DoesNotExist:
#             return Response({"error":"invalid session"}, status=400)
#         if session.used or session.is_expired():
#             return Response({"error":"session expired or used"}, status=400)
#         if verify_otp_hash(otp, session.otp_hash):
#             session.used = True
#             session.save()
#             if session.user:
#                 from rest_framework_simplejwt.tokens import RefreshToken
#                 refresh = RefreshToken.for_user(session.user)
#                 return Response({"access": str(refresh.access_token), "refresh": str(refresh)}, status=200)
#             else:
#                 # No user exists for this aadhaar/uhid: indicate registration needed
#                 return Response({"message":"OTP verified. No patient found. Registration required."}, status=200)
#         else:
#             session.attempts += 1
#             session.save()
#             return Response({"error":"invalid otp"}, status=400)



import random
from datetime import timedelta
from django.utils import timezone
from rest_framework.views import APIView
from rest_framework.response import Response
from accounts.models import User
from .models import OTPSession
from .utils import hash_otp, verify_otp
from rest_framework_simplejwt.tokens import RefreshToken

class RequestOTPView(APIView):
    permission_classes = []

    def post(self, request):
        phone = request.data.get("phone")
        aadhaar = request.data.get("aadhaar")

        user = User.objects.filter(phone=phone).first()

        otp = str(random.randint(100000, 999999))
        print("OTP:", otp)  # mock SMS

        session = OTPSession.objects.create(
            user=user,
            phone=phone,
            otp_hash=hash_otp(otp),
            expires_at=timezone.now() + timedelta(minutes=5)
        )

        return Response({"session_id": str(session.id)})


class VerifyOTPView(APIView):
    permission_classes = []

    def post(self, request):
        session_id = request.data.get("session_id")
        otp = request.data.get("otp")

        try:
            session = OTPSession.objects.get(id=session_id)
        except OTPSession.DoesNotExist:
            return Response({"error": "Invalid session"}, status=400)

        if session.used or session.is_expired():
            return Response({"error": "OTP expired"}, status=400)

        if not verify_otp(otp, session.otp_hash):
            return Response({"error": "Invalid OTP"}, status=400)

        session.used = True
        session.save()

        if not session.user:
            return Response({"message": "Registration required"})

        refresh = RefreshToken.for_user(session.user)
        return Response({
            "access": str(refresh.access_token),
            "refresh": str(refresh)
        })
