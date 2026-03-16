from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter

from .models import Project, ProjectMember, Task, TaskComment
from .serializers import (
    ProjectSerializer,
    ProjectMemberSerializer,
    TaskSerializer,
    TaskCommentSerializer
)


class ProjectViewSet(viewsets.ModelViewSet):

    queryset = Project.objects.all()
    serializer_class = ProjectSerializer

    permission_classes = [IsAuthenticated]

    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ["status", "priority", "is_active"]
    search_fields = ["name", "code", "description"]
    ordering_fields = ["start_date", "name", "budget"]

    # /api/projects/{id}/members/
    @action(detail=True, methods=["get"])
    def members(self, request, pk=None):
        project = self.get_object()
        members = project.members.all()
        serializer = ProjectMemberSerializer(members, many=True)
        return Response(serializer.data)

    # /api/projects/{id}/tasks/
    @action(detail=True, methods=["get"])
    def tasks(self, request, pk=None):
        project = self.get_object()
        tasks = project.tasks.all()
        serializer = TaskSerializer(tasks, many=True)
        return Response(serializer.data)

    # /api/projects/{id}/archive/
    @action(detail=True, methods=["post"])
    def archive(self, request, pk=None):
        project = self.get_object()
        project.is_active = False
        project.save()
        return Response({"status": "Project archived"})


class ProjectMemberViewSet(viewsets.ModelViewSet):

    queryset = ProjectMember.objects.all()
    serializer_class = ProjectMemberSerializer

    permission_classes = [IsAuthenticated]

    filter_backends = [DjangoFilterBackend, SearchFilter]
    filterset_fields = ["project", "role", "is_active"]
    search_fields = ["employee__first_name", "employee__last_name"]

    # /api/project-members/{id}/deactivate/
    @action(detail=True, methods=["post"])
    def deactivate(self, request, pk=None):
        member = self.get_object()
        member.is_active = False
        member.save()
        return Response({"status": "Member deactivated"})


class TaskViewSet(viewsets.ModelViewSet):

    queryset = Task.objects.all()
    serializer_class = TaskSerializer

    permission_classes = [IsAuthenticated]

    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ["project", "status", "priority", "assigned_to"]
    search_fields = ["title", "description"]
    ordering_fields = ["priority", "due_date", "created_at"]

    # /api/tasks/{id}/complete/
    @action(detail=True, methods=["post"])
    def complete(self, request, pk=None):
        task = self.get_object()
        task.status = "DONE"
        task.save()
        return Response({"status": "Task marked as completed"})

    # /api/tasks/{id}/start/
    @action(detail=True, methods=["post"])
    def start(self, request, pk=None):
        task = self.get_object()
        task.status = "IN_PROGRESS"
        task.save()
        return Response({"status": "Task started"})


class TaskCommentViewSet(viewsets.ModelViewSet):

    queryset = TaskComment.objects.all()
    serializer_class = TaskCommentSerializer

    permission_classes = [IsAuthenticated]

    filter_backends = [DjangoFilterBackend]
    filterset_fields = ["task", "author"]

    # /api/task-comments/by-task/?task_id=1
    @action(detail=False, methods=["get"])
    def by_task(self, request):
        task_id = request.query_params.get("task_id")
        comments = TaskComment.objects.filter(task_id=task_id)
        serializer = TaskCommentSerializer(comments, many=True)
        return Response(serializer.data)