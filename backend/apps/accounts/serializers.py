from rest_framework import serializers
from django.contrib.auth import get_user_model

User = get_user_model()


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id', 'phone', 'username', 'first_name', 'last_name', 'email', 'role', 'avatar', 'language', 'phone_verified', 'company')


class RegisterSerializer(serializers.Serializer):
    phone = serializers.CharField()
    code = serializers.CharField(max_length=6, required=False)
    username = serializers.CharField(required=False)
    first_name = serializers.CharField()
    last_name = serializers.CharField(required=False)
    role = serializers.ChoiceField(choices=['seeker', 'employer'])


class SendCodeSerializer(serializers.Serializer):
    phone = serializers.CharField()


class VerifyCodeSerializer(serializers.Serializer):
    phone = serializers.CharField()
    code = serializers.CharField(max_length=6)
