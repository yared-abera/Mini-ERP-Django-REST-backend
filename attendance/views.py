from django.shortcuts import render
from django.utils import timezone
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from rest_framework.response import Response
from decimal import Decimal


from .models import Attendance
from .serializers import AttendanceSerializer


class AttendanceViewSet(viewsets.ModelViewSet):

    queryset = Attendance.objects.all()
    serializer_class = AttendanceSerializer
    permission_classes = [IsAuthenticated]

    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]

    filterset_fields = [
        'employee',
        'date',
        'status',
        'location'
    ]

    search_fields = [
        'employee__first_name',
        'employee__last_name'
    ]

    ordering_fields = [
        'date',
        'working_hours',
        'created_at'
    ]

    @action(detail=False, methods=["post"], url_path="check-in")
    def check_in(self, request):
        employee = getattr(request.user, "employee_profile", None)
        if not employee:
            return Response(
                {"detail": "Employee profile not found."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        today = timezone.localdate()
        attendance, created = Attendance.objects.get_or_create(
            employee=employee,
            date=today,
            defaults={"check_in": today},
        )

        if not created and attendance.check_in:
            return Response(
                {"detail": "Already checked in today."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        if not attendance.check_in:
            attendance.check_in = today
            attendance.save(update_fields=["check_in"])

        return Response({"status": "Checked in"}, status=status.HTTP_201_CREATED)

    @action(detail=False, methods=["post"], url_path="check-out")
    def check_out(self, request):
        employee = getattr(request.user, "employee_profile", None)
        if not employee:
            return Response(
                {"detail": "Employee profile not found."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        today = timezone.localdate()
        attendance = Attendance.objects.filter(employee=employee, date=today).first()
        if not attendance or not attendance.check_in:
            return Response(
                {"detail": "No check-in record for today."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        if attendance.check_out:
            return Response(
                {"detail": "Already checked out today."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        attendance.check_out = today
        attendance.working_hours = Decimal('8.00')
        attendance.overtime_hours = Decimal('0.00')
        attendance.save(update_fields=["check_out", "working_hours", "overtime_hours"])

        return Response({"message": "Checked out"}, status=status.HTTP_200_OK)

    def create(self, request, *args, **kwargs):
        # allow POST /api/attendance/ to create new attendance if needed
        return super().create(request, *args, **kwargs)


