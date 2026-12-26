from rest_framework import viewsets, generics, permissions, filters
from rest_framework.authtoken.models import Token
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from django.shortcuts import render
from django.shortcuts import render
from .models import Project, Category, Task
from .serializers import (
    RegisterSerializer, ProjectSerializer, CategorySerializer, TaskSerializer
)
from .permissions import IsOwner


# Create your views here.

@api_view(["GET"])
@permission_classes([permissions.IsAuthenticated])
def my_token(request):
    token, _ = Token.objects.get_or_create(user=request.user)
    return Response({"token": token.key})


def landing(request):
    return render(request, "tasks/landing.html")


def index(request):
    return render(request, "tasks/index.html")

class RegisterView(generics.CreateAPIView):
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]


class ProjectViewSet(viewsets.ModelViewSet):
    serializer_class = ProjectSerializer
    permission_classes = [permissions.IsAuthenticated, IsOwner]

    def get_queryset(self):
        return Project.objects.filter(owner=self.request.user).prefetch_related("tasks")

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)


class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [permissions.IsAuthenticated]


class TaskViewSet(viewsets.ModelViewSet):
    serializer_class = TaskSerializer
    permission_classes = [permissions.IsAuthenticated, IsOwner]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["title", "description"]
    ordering_fields = ["due_date", "priority", "created_at"]

    def get_queryset(self):
        qs = (
            Task.objects.filter(owner=self.request.user)
            .select_related("project", "category")
        )
        status = self.request.query_params.get("status")
        project_id = self.request.query_params.get("project")
        if status:
            qs = qs.filter(status=status)
        if project_id:
            qs = qs.filter(project_id=project_id)
        return qs

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)


def index(request):
    return render(request, "tasks/index.html")