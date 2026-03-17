from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter

from hr.views import DepartmentViewSet, PositionViewSet, EmployeeViewSet
from leave_management.views import LeaveTypeViewSet, LeaveRequestViewSet
from attendance.views import AttendanceViewSet
from project_management.views import ProjectViewSet, TaskViewSet, ProjectMemberViewSet
from drf_spectacular . views import (
  SpectacularAPIView ,
  SpectacularSwaggerView ,
 )
router = DefaultRouter()

# HR
router.register(r'departments', DepartmentViewSet, basename='departments')
router.register(r'positions', PositionViewSet, basename='positions')
router.register(r'employees', EmployeeViewSet, basename='employees')

# Leave Management
router.register(r'leave-types', LeaveTypeViewSet, basename='leave-types')
router.register(r'leaves', LeaveRequestViewSet, basename='leaves')

# Attendance
router.register(r'attendance', AttendanceViewSet, basename='attendance')

# Project Management
router.register(r'projects', ProjectViewSet, basename='projects')
router.register(r'project-members', ProjectMemberViewSet, basename='project-members')
router.register(r'tasks', TaskViewSet, basename='tasks')


urlpatterns = [

    path('admin/', admin.site.urls),

    # API
    path('api/', include(router.urls)),

    # Authentication
     path('api/auth/', include('accounts.urls')),

    # API documentation
    # ── OpenAPI / Swagger ──────────────────────────────────────────────────
    path("api/schema/", SpectacularAPIView.as_view(), name="schema"),
    path("api/docs/", SpectacularSwaggerView.as_view(url_name="schema"), name="swagger-ui"),

]