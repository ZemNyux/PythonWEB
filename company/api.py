from rest_framework import viewsets
from rest_framework.routers import DefaultRouter

from .models import Client, Contract, Department, Employee, Project
from .serializers import (
    ClientSerializer,
    ContractSerializer,
    DepartmentSerializer,
    EmployeeSerializer,
    ProjectSerializer,
)


class DepartmentViewSet(viewsets.ReadOnlyModelViewSet):
    """List company departments and retrieve one department."""

    queryset = Department.objects.all()
    serializer_class = DepartmentSerializer


class EmployeeViewSet(viewsets.ReadOnlyModelViewSet):
    """List employees with their department names."""

    queryset = Employee.objects.select_related('department').all()
    serializer_class = EmployeeSerializer


class ProjectViewSet(viewsets.ReadOnlyModelViewSet):
    """List company projects and retrieve one project."""

    queryset = Project.objects.all()
    serializer_class = ProjectSerializer


class ClientViewSet(viewsets.ReadOnlyModelViewSet):
    """List company clients and retrieve one client."""

    queryset = Client.objects.all()
    serializer_class = ClientSerializer


class ContractViewSet(viewsets.ReadOnlyModelViewSet):
    """List contracts with their client names."""

    queryset = Contract.objects.select_related('client').all()
    serializer_class = ContractSerializer


api_router = DefaultRouter()
api_router.register('departments', DepartmentViewSet, basename='department')
api_router.register('employees', EmployeeViewSet, basename='employee')
api_router.register('projects', ProjectViewSet, basename='project')
api_router.register('clients', ClientViewSet, basename='client')
api_router.register('contracts', ContractViewSet, basename='contract')
