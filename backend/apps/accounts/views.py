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
                return Response({'token': str(refresh.access_token), 'access': str(refresh.access_token), 'refresh': str(refresh), 'user': UserSerializer(user).data})
            return Response({'verified': True, 'new_user': True})
        return Response({'error': 'Noto\'g\'ri kod yoki kod muddati tugagan'}, status=400)


class RegisterView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        ser = RegisterSerializer(data=request.data)
        if not ser.is_valid():
            return Response(ser.errors, status=400)
        phone = ser.validated_data['phone']
        first_name = ser.validated_data['first_name']
        last_name = ser.validated_data.get('last_name', '')
        username = ser.validated_data.get('username', first_name)
        role = ser.validated_data['role']
        code = ser.validated_data.get('code', '')
        if code:
            if not verify_otp(phone, code):
                return Response({'error': 'Kod noto\'g\'ri yoki muddati tugagan'}, status=400)
        elif not OTPCode.objects.filter(phone=phone, is_verified=True).exists():
            return Response({'error': 'Avval SMS kodni tasdiqlang'}, status=400)
        if User.objects.filter(phone=phone).exists():
            return Response({'error': 'Bu raqam allaqachon ro\'yxatdan o\'tgan'}, status=400)
        user = User.objects.create_user(
            username=username, phone=phone,
            first_name=first_name,
            last_name=last_name,
            role=role
        )
        OTPCode.objects.filter(phone=phone).delete()
        refresh = RefreshToken.for_user(user)
        return Response({'token': str(refresh.access_token), 'access': str(refresh.access_token), 'refresh': str(refresh), 'user': UserSerializer(user).data})


class MeView(generics.RetrieveUpdateAPIView):
    serializer_class = UserSerializer
    permission_classes = [IsAuthenticated]

    def get_object(self):
        return self.request.user
