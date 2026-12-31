
from django.contrib.auth.models import User

from rest_framework import viewsets, generics, status
from rest_framework.permissions import AllowAny, IsAuthenticated, IsAdminUser
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Employee
from .serializers import EmployeeSerializer, RegisterSerializer
from services.external_api import get_external_users
from rest_framework_simplejwt.authentication import JWTAuthentication

from drf_spectacular.utils import extend_schema


@extend_schema(
    tags=['Employees'],
    summary='Manage employees',
    description='Provides employee listing, creation, retrieval, updating and deletion.'
)

class EmployeeViewSet(viewsets.ModelViewSet):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer
    permission_classes = [IsAuthenticated]
    filterset_fields = ['department', 'name', 'email']
    search_fields = ['name', 'email', 'department']
    ordering_fields = ['name', 'email', 'department', 'salary']
    ordering = ['id']

    def list(self, request, *args, **kwargs):
        print("API Version:", request.version)
        return super().list(request, *args, **kwargs)

    @extend_schema(
        summary='List all employees',
        description='Returns all employee records.'
    )
    def list(self, request, *args, **kwargs):
        return super().list(request, *args, **kwargs)

    @extend_schema(
        summary='Create an employee',
        description='Creates a new employee record.'
    )
    def create(self, request, *args, **kwargs):
        return super().create(request, *args, **kwargs)

    @extend_schema(
        summary='Retrieve an employee',
        description='Returns details of a specific employee.'
    )
    def retrieve(self, request, *args, **kwargs):
        return super().retrieve(request, *args, **kwargs)

    @extend_schema(
        summary='Update an employee',
        description='Replaces the details of an existing employee.'
    )
    def update(self, request, *args, **kwargs):
        return super().update(request, *args, **kwargs)

    @extend_schema(
        summary='Partially update an employee',
        description='Updates selected fields of an existing employee.'
    )
    def partial_update(self, request, *args, **kwargs):
        return super().partial_update(request, *args, **kwargs)

    @extend_schema(
        summary='Delete an employee',
        description='Deletes a specific employee record.'
    )
    def destroy(self, request, *args, **kwargs):
        return super().destroy(request, *args, **kwargs)

@extend_schema(
    tags=['Authentication'],
    summary='Register a new user',
    description='Creates a new user account using username, email and password.'
)

class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [AllowAny]

# @extend_schema is provided by drf-spectacular.It allows us to customize how an API endpoint appears in the OpenAPI documentation.
@extend_schema(
    tags=['Authentication'],
    summary='Admin-only access',
    description='Returns a welcome message. Only authenticated admin users can access this endpoint.'
)

@api_view(['GET'])
@permission_classes([IsAdminUser])
def admin_only_view(request):
    return Response({
        "message": "Welcome Admin! You have access to this endpoint."
    })

@extend_schema(
    tags=['External API'],
    summary='Fetch external users',
    description='Fetches user information from an external API. Returns 503 if the external service is unavailable.',
    responses={
        200: dict,
        503: dict,
    }
)

class ExternalUsersView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request):
        users = get_external_users()
        if users is None:
            return Response(
                {"error": "External service is currently unavailable"},
                status=status.HTTP_503_SERVICE_UNAVAILABLE
            )
        return Response(users, status=status.HTTP_200_OK)
