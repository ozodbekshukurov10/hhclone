from rest_framework import serializers
from django.contrib.auth import get_user_model

User = get_user_model()


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id', 'phone', 'first_name', 'last_name', 'email', 'role', 'avatar', 'language', 'phone_verified')


class RegisterSerializer(serializers.Serializer):
    phone = serializers.CharField()
    full_name = serializers.CharField()
    role = serializers.ChoiceField(choices=['seeker', 'employer'])


class SendCodeSerializer(serializers.Serializer):
    phone = serializers.CharField()


class VerifyCodeSerializer(serializers.Serializer):
    phone = serializers.CharField()
    code = serializers.CharField(max_length=6)
