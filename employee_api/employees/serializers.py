
from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Employee
from django.contrib.auth.password_validation import validate_password

class EmployeeSerializer(serializers.ModelSerializer):

    def validate_salary(self, value):
        if value < 0:
            raise serializers.ValidationError("Salary cannot be negative.")
        return value

    class Meta:
        model = Employee
        fields = '__all__'


class RegisterSerializer(serializers.ModelSerializer):

    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'password']
    def validate_password(self, value):
        validate_password(value)
        return value

    def create(self, validated_data):
        return User.objects.create_user(**validated_data)
