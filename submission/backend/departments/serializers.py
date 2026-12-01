from rest_framework import serializers
from datetime import date
from .models import Department

class DepartmentSerializer(serializers.ModelSerializer):
    student_count = serializers.IntegerField(source='students.count', read_only=True)

    class Meta:
        model = Department
        fields = '__all__'
        read_only_fields = ('created_at', 'updated_at')

    def validate_department_name(self, value):
        value = value.strip()
        if not value:
            raise serializers.ValidationError('Department name is required.')
        return value

    def validate_department_code(self, value):
        value = value.strip().upper()
        if not value:
            raise serializers.ValidationError('Department code is required.')
        return value

    def validate_contact_number(self, value):
        value = value.strip()
        if not value.isdigit() or len(value) != 10:
            raise serializers.ValidationError('Contact number must contain exactly 10 digits.')
        return value

    def validate_established_date(self, value):
        if value and value > date.today():
            raise serializers.ValidationError('Established date cannot be in the future.')
        return value

    def validate(self, attrs):
        if 'department_name' in attrs:
            qs = Department.objects.filter(department_name__iexact=attrs['department_name'].strip())
            if self.instance:
                qs = qs.exclude(pk=self.instance.pk)
            if qs.exists():
                raise serializers.ValidationError({'department_name': 'A department with this name already exists.'})
        if 'department_code' in attrs:
            qs = Department.objects.filter(department_code__iexact=attrs['department_code'].strip())
            if self.instance:
                qs = qs.exclude(pk=self.instance.pk)
            if qs.exists():
                raise serializers.ValidationError({'department_code': 'A department with this code already exists.'})
        return attrs
