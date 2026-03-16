from rest_framework import serializers
from .models import Project, ProjectMember, Task, TaskComment


class ProjectSerializer(serializers.ModelSerializer):
    completion_percentage = serializers.ReadOnlyField()
    remaining_budget = serializers.ReadOnlyField()

    class Meta:
        model = Project
        fields = [
            'id', 'name', 'code', 'description',
            'project_manager', 'status', 'priority',
            'start_date', 'end_date',
            'budget', 'spent_budget',
            'github_url', 'is_active',
            'completion_percentage', 'remaining_budget',
            'created_at', 'updated_at'
        ]
        read_only_fields = [
            'id', 'completion_percentage',
            'remaining_budget', 'created_at', 'updated_at'
        ]

    def validate(self, attrs):
        if attrs.get('budget') and attrs.get('spent_budget'):
            if attrs['spent_budget'] > attrs['budget']:
                raise serializers.ValidationError(
                    "Spent budget cannot exceed total budget."
                )
        return attrs


class ProjectMemberSerializer(serializers.ModelSerializer):
    employee_name = serializers.CharField(
        source='employee.full_name', read_only=True
    )
    project_code = serializers.CharField(
        source='project.code', read_only=True
    )

    class Meta:
        model = ProjectMember
        fields = [
            'id', 'project', 'project_code',
            'employee', 'employee_name',
            'role', 'joined_at', 'is_active'
        ]
        read_only_fields = ['id', 'joined_at']


class TaskSerializer(serializers.ModelSerializer):
    project_code = serializers.CharField(
        source='project.code', read_only=True
    )
    assigned_to_name = serializers.CharField(
        source='assigned_to.full_name', read_only=True
    )
    created_by_name = serializers.CharField(
        source='created_by.full_name', read_only=True
    )

    class Meta:
        model = Task
        fields = [
            'id', 'project', 'project_code',
            'title', 'description',
            'assigned_to', 'assigned_to_name',
            'created_by', 'created_by_name',
            'status', 'priority',
            'due_date',
            'estimated_hours', 'actual_hours',
            'tags', 'completed_at',
            'created_at', 'updated_at'
        ]
        read_only_fields = [
            'id', 'completed_at',
            'created_at', 'updated_at'
        ]

    def validate(self, attrs):
        if attrs.get('estimated_hours') and attrs.get('actual_hours'):
            if attrs['actual_hours'] > attrs['estimated_hours'] * 5:
                raise serializers.ValidationError(
                    "Actual hours logged seem unusually high."
                )
        return attrs


class TaskCommentSerializer(serializers.ModelSerializer):
    author_name = serializers.CharField(
        source='author.full_name', read_only=True
    )

    class Meta:
        model = TaskComment
        fields = [
            'id', 'task',
            'author', 'author_name',
            'content',
            'created_at', 'updated_at'
        ]
        read_only_fields = [
            'id', 'created_at', 'updated_at'
        ]