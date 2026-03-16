from rest_framework import serializers
from .models import Attendance


class AttendanceSerializer(serializers.ModelSerializer):

    employee_name = serializers.CharField(
        source='employee.full_name',
        read_only=True
    )

    is_complete = serializers.ReadOnlyField()

    class Meta:
        model = Attendance
        fields = [
            'id',
            'employee',
            'employee_name',
            'date',
            'check_in',
            'check_out',
            'working_hours',
            'overtime_hours',
            'status',
            'location',
            'ip_address',
            'notes',
            'is_complete',
            'created_at',
            'updated_at'
        ]

        read_only_fields = [
            'id',
            'working_hours',
            'overtime_hours',
            'is_complete',
            'created_at',
            'updated_at'
        ]

    def validate(self, attrs):

        check_in = attrs.get('check_in')
        check_out = attrs.get('check_out')

        if check_in and check_out:
            if check_out < check_in:
                raise serializers.ValidationError(
                    "Check-out time cannot be earlier than check-in time."
                )

        return attrs