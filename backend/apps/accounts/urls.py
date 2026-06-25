from django.urls import path
from .views import SendCodeView, VerifyCodeView, RegisterView, MeView

urlpatterns = [
    path('send-code/', SendCodeView.as_view()),
    path('verify-code/', VerifyCodeView.as_view()),
    path('register/', RegisterView.as_view()),
    path('me/', MeView.as_view()),
]
