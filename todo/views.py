from rest_framework import generics, viewsets, permissions
from rest_framework.response import Response
from rest_framework.authtoken.models import Token
from rest_framework.authtoken.views import ObtainAuthToken
from django.contrib.auth.models import User
from .models import Task
from .serializers import RegisterSerializer, TaskSerializer

# 1. Ro'yxatdan o'tish View (Register)
class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny] # Hamma foydalana oladi

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        # Foydalanuvchi yaratilishi bilan unga token generatsiya qilamiz
        token, created = Token.objects.get_or_create(user=user)
        return Response({
            "user": {
                "username": user.username,
                "email": user.email
            },
            "token": token.key
        })


class CustomObtainAuthToken(ObtainAuthToken):
    # DRF ning tayyor ObtainAuthToken classidan voris olamiz
    pass

# 3. Vazifalar CRUD View (Faqat tizimga kirganlar uchun)
class TaskViewSet(viewsets.ModelViewSet):
    serializer_class = TaskSerializer
    permission_classes = [permissions.IsAuthenticated] # Faqat login qilganlar kiradi

    def get_queryset(self):
        # Faqat so'rov yuborgan foydalanuvchining vazifalarini qaytaradi
        return Task.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
       
        serializer.save(user=self.request.user)