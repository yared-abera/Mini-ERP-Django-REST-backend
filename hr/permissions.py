from rest_framework.permissions import BasePermission, SAFE_METHODS


class IsHR(BasePermission):
    """
    Only HR staff can access
    """

    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.is_staff


class IsOwnerOrHR(BasePermission):
    """
    Employee can access own data OR HR can access all
    """

    def has_object_permission(self, request, view, obj):
        # HR can access everything
        if request.user.is_staff:
            return True

        # Employee can access own record
        return obj.user == request.user


class IsManagerOrHR(BasePermission):
    """
    Manager or HR permissions
    """

    def has_permission(self, request, view):
        return (
            request.user.is_authenticated and
            (request.user.is_staff or getattr(request.user, "is_manager", False))
        )


class ReadOnly(BasePermission):
    """
    Allow read-only access
    """

    def has_permission(self, request, view):
        return request.method in SAFE_METHODS