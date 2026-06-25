from rest_framework import viewsets, status, generics, permissions
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import get_user_model
from django.conf import settings
from .serializers import UserSerializer, RegisterSerializer, SendCodeSerializer, VerifyCodeSerializer
from .services import save_and_send_otp, verify_otp
from .models import OTPCode

User = get_user_model()


class SendCodeView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        ser = SendCodeSerializer(data=request.data)
        if not ser.is_valid():
            return Response(ser.errors, status=400)
        phone = ser.validated_data['phone']
        otp = save_and_send_otp(phone)
        resp = {'message': 'Kod yuborildi'}
        if settings.DEBUG:
            resp['code'] = otp.code
        return Response(resp)


class VerifyCodeView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        ser = VerifyCodeSerializer(data=request.data)
        if not ser.is_valid():
            return Response(ser.errors, status=400)
        phone = ser.validated_data['phone']
        code = ser.validated_data['code']
        if verify_otp(phone, code):
            user = User.objects.filter(phone=phone).first()
            if user:
                refresh = RefreshToken.for_user(user)
                return Response({'access': str(refresh.access_token), 'refresh': str(refresh), 'user': UserSerializer(user).data})
            return Response({'verified': True, 'new_user': True})
        return Response({'error': 'Noto\'g\'ri kod yoki kod muddati tugagan'}, status=400)


class RegisterView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        ser = RegisterSerializer(data=request.data)
        if not ser.is_valid():
            return Response(ser.errors, status=400)
        phone = ser.validated_data['phone']
        full_name = ser.validated_data['full_name']
        role = ser.validated_data['role']
        if not OTPCode.objects.filter(phone=phone, is_verified=True).exists():
            return Response({'error': 'Avval SMS kodni tasdiqlang'}, status=400)
        if User.objects.filter(phone=phone).exists():
            return Response({'error': 'Bu raqam allaqachon ro\'yxatdan o\'tgan'}, status=400)
        name_parts = full_name.strip().split(' ', 1)
        user = User.objects.create_user(
            username=phone, phone=phone,
            first_name=name_parts[0],
            last_name=name_parts[1] if len(name_parts) > 1 else '',
            role=role
        )
        OTPCode.objects.filter(phone=phone).delete()
        refresh = RefreshToken.for_user(user)
        return Response({'access': str(refresh.access_token), 'refresh': str(refresh), 'user': UserSerializer(user).data})


class MeView(generics.RetrieveUpdateAPIView):
    serializer_class = UserSerializer
    permission_classes = [IsAuthenticated]

    def get_object(self):
        return self.request.user
