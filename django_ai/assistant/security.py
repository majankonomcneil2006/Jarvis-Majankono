import secrets
from django.conf import settings
from rest_framework.permissions import BasePermission
class InternalServiceTokenPermission(BasePermission):
    message="A valid internal MAIS service token is required."
    def has_permission(self, request, view):
        expected=settings.MAIS_INTERNAL_API_TOKEN
        supplied=request.headers.get("X-MAIS-Token","")
        return bool(expected and supplied and secrets.compare_digest(expected,supplied))
