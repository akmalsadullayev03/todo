from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import RegisterView, CustomObtainAuthToken, TaskViewSet

# Task-lar uchun router (avtomatik CRUD url-larini yaratib beradi)
router = DefaultRouter()
router.register(r'tasks', TaskViewSet, basename='task')

urlpatterns = [
    # Autentifikatsiya (Ro'yxatdan o'tish va Login)
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', CustomObtainAuthToken.as_view(), name='login'),
    
    # Vazifalar bilan ishlash (CRUD endpoints)
    path('', include(router.urls)),
]