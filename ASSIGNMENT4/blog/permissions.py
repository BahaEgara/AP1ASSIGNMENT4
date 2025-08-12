from rest_framework.permissions import BasePermission

class ActionBasedModelPermission(BasePermission):
    perms_map = {
        'GET': ['view'],
        'HEAD': ['view'],
        'OPTIONS': ['view'],
        'POST': ['add'],
        'PUT': ['change'],
        'PATCH': ['change'],
        'DELETE': ['delete']
    }

    def _get_model(self, view):
        queryset = getattr(view, 'queryset', None)
        if queryset is not None:
            return queryset.model
        return None

    def has_permission(self, request, view):
        model = self._get_model(view)
        if model is None:
            return True
        perm_prefixes = self.perms_map.get(request.method, [])
        app_label = model._meta.app_label
        model_name = model._meta.model_name
        for prefix in perm_prefixes:
            perm = f"{app_label}.{prefix}_{model_name}"
            if request.user.has_perm(perm):
                return True
        if request.user and (request.user.is_staff or request.user.is_superuser):
            return True
        return False
