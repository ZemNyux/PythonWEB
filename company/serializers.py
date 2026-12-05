from rest_framework import serializers

from .models import Client, Contract, Department, Employee, Project


class DepartmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Department
        fields = ['id', 'name', 'code', 'description', 'head_name', 'is_active']


class EmployeeSerializer(serializers.ModelSerializer):
    department_name = serializers.CharField(source='department.name', read_only=True)

    class Meta:
        model = Employee
        fields = ['id', 'full_name', 'position', 'email', 'phone', 'department', 'department_name']


class ProjectSerializer(serializers.ModelSerializer):
    status_label = serializers.CharField(source='get_status_display', read_only=True)

    class Meta:
        model = Project
        fields = ['id', 'title', 'code', 'status', 'status_label', 'budget', 'start_date']


class ClientSerializer(serializers.ModelSerializer):
    class Meta:
        model = Client
        fields = ['id', 'name', 'industry', 'contact_email', 'country', 'is_active']


class ContractSerializer(serializers.ModelSerializer):
    client_name = serializers.CharField(source='client.name', read_only=True)

    class Meta:
        model = Contract
        fields = ['id', 'number', 'title', 'amount', 'signed_on', 'client', 'client_name']
