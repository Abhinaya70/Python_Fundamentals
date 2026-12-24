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

class EmployeeViewSet(viewsets.ModelViewSet):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer
    permission_classes = [IsAuthenticated]

class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [AllowAny]

@api_view(['GET'])
@permission_classes([IsAdminUser])
def admin_only_view(request):
    return Response({
        "message": "Welcome Admin! You have access to this endpoint."
    })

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
