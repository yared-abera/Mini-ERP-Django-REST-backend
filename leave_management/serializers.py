from rest_framework import serializers
from .models import LeaveType, LeaveRequest


class LeaveTypeSerializer(serializers.ModelSerializer):

    class Meta:
        model = LeaveType
        fields = [
            'id', 'name', 'code',
            'max_days_per_year',
            'requires_approval',
            'is_paid',
            'carry_forward',
            'description',
            'is_active',
            'created_at'
        ]
        read_only_fields = ['id', 'created_at']


class LeaveRequestSerializer(serializers.ModelSerializer):

    employee_name = serializers.CharField(
        source='employee.full_name',
        read_only=True
    )

    leave_type_name = serializers.CharField(
        source='leave_type.name',
        read_only=True
    )

    reviewer_name = serializers.CharField(
        source='reviewed_by.full_name',
        read_only=True
    )

    class Meta:
        model = LeaveRequest
        fields = [
            'id',
            'employee',
            'employee_name',
            'leave_type',
            'leave_type_name',
            'start_date',
            'end_date',
            'total_days',
            'reason',
            'status',
            'reviewed_by',
            'reviewer_name',
            'reviewed_at',
            'review_comment',
            'attachment',
            'created_at',
            'updated_at'
        ]

        read_only_fields = [
            'id',
            'total_days',
            'status',
            'reviewed_by',
            'reviewed_at',
            'created_at',
            'updated_at'
        ]

    def validate(self, attrs):

        start = attrs.get('start_date')
        end = attrs.get('end_date')

        if start and end:
            if end < start:
                raise serializers.ValidationError(
                    "End date cannot be before start date."
                )

        return attrs