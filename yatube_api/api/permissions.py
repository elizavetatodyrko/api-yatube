from rest_framework import permissions


class IsAuthorOrReadOnly(permissions.BasePermission):
    """
    Доступ к API есть только у аутентифицированных пользователей.
    Изменять и удалять объект может только его автор,
    остальным доступно только чтение (GET/HEAD/OPTIONS).
    """

    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated

    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True
        return obj.author == request.user
