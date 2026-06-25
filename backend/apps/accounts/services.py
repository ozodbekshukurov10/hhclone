import random
from datetime import timedelta
from django.utils import timezone
from django.conf import settings
from .models import OTPCode


def generate_otp():
    return str(random.randint(100000, 999999))


def send_sms(phone, code):
    if settings.DEBUG:
        print(f"[SMS DEBUG] To {phone}: code={code}")
        return True
    import requests
    try:
        resp = requests.post("https://app.playmobile.uz/api/sendsms", json={
            "api_key": settings.SMS_API_KEY,
            "sender": settings.SMS_SENDER,
            "phone": phone,
            "text": f"HH.Clone: Tasdiqlash kodi {code}"
        }, timeout=10)
        return resp.status_code == 200
    except Exception as e:
        print(f"[SMS ERROR] {e}")
        return False


def save_and_send_otp(phone):
    OTPCode.objects.filter(phone=phone, is_verified=False).delete()
    code = generate_otp()
    otp = OTPCode.objects.create(phone=phone, code=code)
    send_sms(phone, code)
    return otp


def verify_otp(phone, code):
    otp = OTPCode.objects.filter(
        phone=phone, code=code, is_verified=False,
        created_at__gte=timezone.now() - timedelta(minutes=5)
    ).last()
    if otp:
        otp.is_verified = True
        otp.save()
        OTPCode.objects.filter(phone=phone, is_verified=False).delete()
        return True
    return False
