from rest_framework import generics, permissions
from rest_framework_simplejwt.views import TokenObtainPairView
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter
from django.contrib.auth.models import User
from .models import Task
from .serializers import RegisterSerializer, TaskSerializer


class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    permission_classes = (permissions.AllowAny,)
    serializer_class = RegisterSerializer


class LoginView(TokenObtainPairView):
    permission_classes = (permissions.AllowAny,)



class TaskListCreateView(generics.ListCreateAPIView):
    serializer_class = TaskSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, SearchFilter]
    
    # Features: Filters & Search
    filterset_fields = ['status', 'priority']
    search_fields = ['title']

    def get_queryset(self):
        # Users can only see their own tasks
        return Task.objects.filter(created_by=self.request.user).order_by('-created_at')

    def perform_create(self, serializer):
        # Automatically set created_by to the currently logged-in user
        serializer.save(created_by=self.request.user)


class TaskDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = TaskSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        # Users can only modify/view details of their own tasks
        return Task.objects.filter(created_by=self.request.user)