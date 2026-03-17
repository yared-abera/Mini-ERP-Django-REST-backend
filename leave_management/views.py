from django.shortcuts import render

from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter

from hr.permissions import IsHR, IsOwnerOrHR
from .models import LeaveType, LeaveRequest
from .serializers import LeaveTypeSerializer, LeaveRequestSerializer


class LeaveTypeViewSet(viewsets.ModelViewSet):
    queryset = LeaveType.objects.all()
    serializer_class = LeaveTypeSerializer

    permission_classes = [IsAuthenticated]

    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]

    filterset_fields = ['is_active', 'is_paid']
    search_fields = ['name', 'code']
    ordering_fields = ['name', 'created_at']


class LeaveRequestViewSet(viewsets.ModelViewSet):

    queryset = LeaveRequest.objects.all()
    serializer_class = LeaveRequestSerializer

    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]

    def get_permissions(self):
        if self.action in ['approve', 'reject']:
            return [IsHR()]  # Only HR (staff) can approve/reject
        elif self.action in ['retrieve', 'update']:
            return [IsOwnerOrHR()]
        return [IsAuthenticated()]

    def create(self, request, *args, **kwargs):
        employee = getattr(request.user, 'employee_profile', None)
        if not employee:
            return Response(
                {'detail': 'Employee profile not found.'},
                status=status.HTTP_400_BAD_REQUEST,
            )

        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save(employee=employee)

        headers = self.get_success_headers(serializer.data)
        return Response(serializer.data, status=status.HTTP_201_CREATED, headers=headers)

    @action(detail=True, methods=['post'])
    def approve(self, request, pk=None):
        leave = self.get_object()
        if leave.status != 'PENDING':
            return Response(
                {'detail': 'Only pending requests can be approved.'},
                status=status.HTTP_400_BAD_REQUEST,
            )

        reviewer = getattr(request.user, 'employee_profile', None)
        comment = request.data.get('comment', '')

        leave.approve(reviewer=reviewer, comment=comment)

        serializer = self.get_serializer(leave)
        return Response(serializer.data, status=status.HTTP_200_OK)

    @action(detail=True, methods=['post'])
    def reject(self, request, pk=None):
        leave = self.get_object()
        if leave.status != 'PENDING':
            return Response(
                {'detail': 'Only pending requests can be rejected.'},
                status=status.HTTP_400_BAD_REQUEST,
            )

        reviewer = getattr(request.user, 'employee_profile', None)
        comment = request.data.get('comment', '')

        leave.reject(reviewer=reviewer, comment=comment)

        serializer = self.get_serializer(leave)
        return Response(serializer.data, status=status.HTTP_200_OK)

    filterset_fields = [
        'employee',
        'leave_type',
        'status'
    ]
    search_fields = [
        'employee__first_name',
        'employee__last_name',
        'reason'
    ]
    ordering_fields = [
        'start_date',
        'end_date',
        'created_at'
    ]