from django.shortcuts import render
from rest_framework import generics
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.exceptions import ValidationError
from django.db.models import Count
from students.models import Student
from students.serializers import StudentSerializer
from .models import Department
from .serializers import DepartmentSerializer

class DepartmentListCreateView(generics.ListCreateAPIView):
    serializer_class = DepartmentSerializer
    def get_queryset(self):
        qs = Department.objects.annotate(student_count=Count('students'))
        search = self.request.query_params.get('search')
        is_active = self.request.query_params.get('is_active')
        if search:
            qs = qs.filter(department_name__icontains=search) | qs.filter(department_code__icontains=search)
        if is_active is not None:
            if is_active.lower() not in ('true', 'false'):
                raise ValidationError({'is_active': 'Use true or false.'})
            qs = qs.filter(is_active=is_active.lower() == 'true')
        return qs

class DepartmentDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Department.objects.annotate(student_count=Count('students'))
    serializer_class = DepartmentSerializer
    def destroy(self, request, *args, **kwargs):
        department = self.get_object()
        if department.students.exists():
            raise ValidationError({'detail': 'This department cannot be deleted because students are associated with it.'})
        return super().destroy(request, *args, **kwargs)

class DepartmentStudentsView(generics.ListAPIView):
    serializer_class = StudentSerializer
    def get_queryset(self):
        department_id = self.kwargs['pk']
        if not Department.objects.filter(pk=department_id).exists():
            raise ValidationError({'detail': 'Department not found.'})
        return Student.objects.filter(department_id=department_id)

class DashboardSummaryView(APIView):
    def get(self, request):
        department_counts = list(Department.objects.annotate(student_count=Count('students')).values('id', 'department_name', 'department_code', 'student_count'))
        return Response({'total_departments': Department.objects.count(), 'total_students': Student.objects.count(), 'active_students': Student.objects.filter(student_status='Active').count(), 'inactive_students': Student.objects.filter(student_status='Inactive').count(), 'department_wise': department_counts})
