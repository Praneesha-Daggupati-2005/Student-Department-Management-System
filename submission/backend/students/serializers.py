from rest_framework import serializers
from datetime import date
from decimal import Decimal
from .models import Student
from departments.models import Department

class StudentSerializer(serializers.ModelSerializer):
    department_name = serializers.CharField(source='department.department_name', read_only=True)

    class Meta:
        model = Student
        fields = '__all__'
        read_only_fields = ('created_at', 'updated_at')

    def validate_phone_number(self, value):
        value = value.strip()
        if not value.isdigit() or len(value) != 10:
            raise serializers.ValidationError('Phone number must contain exactly 10 digits.')
        return value

    def validate_roll_number(self, value):
        value = value.strip()
        if not value:
            raise serializers.ValidationError('Roll number is required.')
        return value

    def validate_date_of_birth(self, value):
        today = date.today()
        if value > today:
            raise serializers.ValidationError('Date of birth cannot be in the future.')
        age = today.year - value.year - ((today.month, today.day) < (value.month, value.day))
        if age < 16:
            raise serializers.ValidationError('Student must be at least 16 years old.')
        return value

    def validate_admission_date(self, value):
        if value > date.today():
            raise serializers.ValidationError('Admission date cannot be in the future.')
        return value

    def validate_percentage(self, value):
        if value < Decimal('0') or value > Decimal('100'):
            raise serializers.ValidationError('Percentage must be between 0 and 100.')
        return value

    def validate_department(self, department):
        if department is not None and not department.is_active:
            if self.instance is not None and self.instance.department_id == department.pk:
                return department
            raise serializers.ValidationError('Only active departments can be selected.')
        return department

    def validate(self, attrs):
        department = attrs.get('department', getattr(self.instance, 'department', None))
        if department is not None and not department.is_active:
            unchanged_existing_department = self.instance is not None and self.instance.department_id == department.pk
            if not unchanged_existing_department:
                raise serializers.ValidationError({'department': 'Only active departments can be selected.'})
        for field in ('roll_number', 'email'):
            if field in attrs:
                value = attrs[field].strip() if isinstance(attrs[field], str) else attrs[field]
                qs = Student.objects.filter(**{field: value})
                if self.instance:
                    qs = qs.exclude(pk=self.instance.pk)
                if qs.exists():
                    raise serializers.ValidationError({field: f'A student with this {field.replace("_", " ")} already exists.'})
        return attrs
