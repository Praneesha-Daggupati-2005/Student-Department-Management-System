from django.shortcuts import render
from rest_framework import generics
from rest_framework.exceptions import ValidationError
from rest_framework.response import Response
from django.db.models import Q
from .models import Student
from .serializers import StudentSerializer

class StudentListCreateView(generics.ListCreateAPIView):
    serializer_class = StudentSerializer
    def get_queryset(self):
        qs = Student.objects.select_related('department')
        search = self.request.query_params.get('search')
        department = self.request.query_params.get('department')
        status = self.request.query_params.get('status')
        if search:
            qs = qs.filter(Q(first_name__icontains=search) | Q(last_name__icontains=search) | Q(roll_number__icontains=search))
        if department:
            qs = qs.filter(department_id=department)
        if status:
            if status not in ('Active', 'Inactive', 'Graduated'):
                raise ValidationError({'status': 'Use Active, Inactive or Graduated.'})
            qs = qs.filter(student_status=status)
        return qs

class StudentDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Student.objects.select_related('department')
    serializer_class = StudentSerializer

    def update(self, request, *args, **kwargs):
        partial = kwargs.pop('partial', False)
        instance = self.get_object()
        if not partial and 'department' not in request.data:
            raise ValidationError({'department': 'This field is required.'})
        serializer = self.get_serializer(instance, data=request.data, partial=partial)
        serializer.is_valid(raise_exception=True)
        self.perform_update(serializer)
        return Response(serializer.data)
