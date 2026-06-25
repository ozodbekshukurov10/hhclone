from rest_framework import viewsets, permissions, status
from rest_framework.response import Response
from rest_framework.decorators import action
from .models import PaymentPackage, Payment
from .serializers import PaymentPackageSerializer, PaymentSerializer


class PaymentPackageViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = PaymentPackage.objects.filter(is_active=True)
    serializer_class = PaymentPackageSerializer
    permission_classes = [permissions.AllowAny]


class PaymentViewSet(viewsets.ModelViewSet):
    serializer_class = PaymentSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Payment.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    @action(detail=False, methods=['post'])
    def payme_webhook(self, request):
        data = request.data
        transaction_id = data.get('transaction')
        payment = Payment.objects.filter(transaction_id=transaction_id).first()
        if payment and data.get('status') == 'paid':
            payment.status = 'paid'
            payment.save()
        return Response({'ok': True})
