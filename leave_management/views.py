from django.shortcuts import render

from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter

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
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]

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