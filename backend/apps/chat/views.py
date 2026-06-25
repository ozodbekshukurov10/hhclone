from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db.models import Q
from .models import Conversation, Message
from .serializers import ConversationSerializer, MessageSerializer


class ConversationViewSet(viewsets.ModelViewSet):
    serializer_class = ConversationSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        return Conversation.objects.filter(
            Q(participants=user) | Q(type='public')
        ).distinct().order_by('-updated_at')

    def perform_create(self, serializer):
        conv = serializer.save()
        conv.participants.add(self.request.user)

    @action(detail=False, methods=['get'])
    def public(self, request):
        chats = Conversation.objects.filter(type='public').order_by('-updated_at')
        return Response(ConversationSerializer(chats, many=True, context={'request': request}).data)

    @action(detail=False, methods=['post'])
    def open(self, request):
        other_id = request.data.get('user_id')
        if not other_id:
            return Response({'error': 'user_id kerak'}, status=400)
        other = request.user.__class__.objects.filter(id=other_id).first()
        if not other:
            return Response({'error': 'Foydalanuvchi topilmadi'}, status=404)
        conv = Conversation.objects.filter(
            type='private', participants=request.user
        ).filter(participants=other).first()
        if not conv:
            conv = Conversation.objects.create(type='private')
            conv.participants.add(request.user, other)
        return Response(ConversationSerializer(conv, context={'request': request}).data)

    @action(detail=False, methods=['post'])
    def self_chat(self, request):
        conv, _ = Conversation.objects.get_or_create(
            type='self',
            defaults={'title': f"{request.user.get_full_name() or request.user.phone} — Eslatmalar"}
        )
        if request.user not in conv.participants.all():
            conv.participants.add(request.user)
        return Response(ConversationSerializer(conv, context={'request': request}).data)

    @action(detail=True, methods=['get', 'post'])
    def messages(self, request, pk=None):
        conversation = self.get_object()
        if request.method == 'GET':
            msgs = conversation.messages.all()
            msgs.filter(is_read=False).exclude(sender=request.user).update(is_read=True)
            return Response(MessageSerializer(msgs, many=True).data)

        data = request.data.copy()
        if 'file' in request.FILES:
            data['file'] = request.FILES['file']
        if 'image' in request.FILES:
            data['image'] = request.FILES['image']

        ser = MessageSerializer(data=data)
        if ser.is_valid():
            ser.save(conversation=conversation, sender=request.user)
            conversation.save()
            return Response(ser.data, status=status.HTTP_201_CREATED)
        return Response(ser.errors, status=400)

    @action(detail=False, methods=['post'])
    def report(self, request):
        title = request.data.get('title', 'Xatolik hisoboti')
        text = request.data.get('text', '')
        conv, _ = Conversation.objects.get_or_create(
            type='public', title='Xatoliklar va takliflar',
            defaults={'type': 'public'}
        )
        msg = Message.objects.create(
            conversation=conv, sender=request.user,
            text=f"**[{request.user.get_full_name() or request.user.phone}] {title}**\n\n{text}"
        )
        return Response(MessageSerializer(msg).data, status=201)
