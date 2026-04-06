from rest_framework.permissions import BasePermission

class IsAdmin(BasePermission):

    def has_permission(self, request, view):
        role = request.headers.get("role")

        return role == "admin"


class IsAnalyst(BasePermission):

    def has_permission(self, request, view):
        role = request.headers.get("role")

        return role in ["admin", "analyst"]


class IsViewer(BasePermission):

    def has_permission(self, request, view):
        role = request.headers.get("role")

        return role in ["admin", "analyst", "viewer"]