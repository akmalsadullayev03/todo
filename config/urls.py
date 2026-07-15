from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from todo.views import RegisterView, CustomObtainAuthToken, TaskViewSet

router = DefaultRouter()
router.register(r'tasks', TaskViewSet, basename='task')

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Auth endpoints
    path('api/register/', RegisterView.as_view(), name='register'),
    path('api/login/', CustomObtainAuthToken.as_view(), name='login'),
    
    # Tasks CRUD (api/tasks/)
    path('api/', include(router.urls)),
]