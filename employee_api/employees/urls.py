
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import EmployeeViewSet, RegisterView, admin_only_view, ExternalUsersView

router = DefaultRouter()
router.register('employees', EmployeeViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('register/', RegisterView.as_view(), name='register'),
    path('admin-only/', admin_only_view, name='admin_only'),
    path('external-users/', ExternalUsersView.as_view(), name='external_users'),
]
