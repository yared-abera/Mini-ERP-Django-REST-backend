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

    # /api/projects/{id}/start/
    @action(detail=True, methods=["post"])
    def start(self, request, pk=None):
        project = self.get_object()

        if project.status != "PLANNING":
            return Response({"error": "Only planning projects can be started"}, status=400)

        project.status = "IN_PROGRESS"
        project.save(update_fields=["status"])
        return Response({"status": "Project started"})

    # /api/projects/{id}/complete/
    @action(detail=True, methods=["post"])
    def complete(self, request, pk=None):
        project = self.get_object()

        if project.status != "IN_PROGRESS":
            return Response({"error": "Only in-progress projects can be completed"}, status=400)

        project.status = "COMPLETED"
        project.save(update_fields=["status"])
        return Response({"status": "Project completed"})

    # /api/projects/{id}/cancel/
    @action(detail=True, methods=["post"])
    def cancel(self, request, pk=None):
        project = self.get_object()

        if project.status == "COMPLETED":
            return Response({"error": "Completed project cannot be cancelled"}, status=400)

        project.status = "CANCELLED"
        project.save(update_fields=["status"])
        return Response({"status": "Project cancelled"})


class ProjectMemberViewSet(viewsets.ModelViewSet):

    queryset = ProjectMember.objects.all()
    serializer_class = ProjectMemberSerializer

    permission_classes = [IsAuthenticated]

    filter_backends = [DjangoFilterBackend, SearchFilter]
    filterset_fields = ["project", "role", "is_active"]
    search_fields = ["employee__first_name", "employee__last_name"]

    # /api/project-members/{id}/activate/
    @action(detail=True, methods=["post"])
    def activate(self, request, pk=None):
        member = self.get_object()
        member.is_active = True
        member.save(update_fields=["is_active"])
        return Response({"status": "Member activated"})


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