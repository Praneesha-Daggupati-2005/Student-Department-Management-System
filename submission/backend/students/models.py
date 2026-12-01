from django.db import models
from django.db.models import CheckConstraint, Q
from django.core.validators import RegexValidator
from django.core.exceptions import ValidationError
from django.utils import timezone
from departments.models import Department

phone_validator = RegexValidator(r'^\d{10}$', 'Exactly 10 digits are required.')

class Student(models.Model):
    GENDER_CHOICES = [('Male', 'Male'), ('Female', 'Female'), ('Other', 'Other')]
    STATUS_CHOICES = [('Active', 'Active'), ('Inactive', 'Inactive'), ('Graduated', 'Graduated')]

    roll_number = models.CharField(max_length=20, unique=True)
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    email = models.EmailField(unique=True)
    phone_number = models.CharField(max_length=10, validators=[phone_validator])
    date_of_birth = models.DateField()
    gender = models.CharField(max_length=6, choices=GENDER_CHOICES)
    address = models.TextField()
    admission_date = models.DateField()
    course_name = models.CharField(max_length=100)
    percentage = models.DecimalField(max_digits=5, decimal_places=2)
    student_status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='Active')
    department = models.ForeignKey(Department, on_delete=models.PROTECT, related_name='students')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ('roll_number',)
        constraints = [CheckConstraint(condition=Q(percentage__gte=0) & Q(percentage__lte=100), name='student_percentage_range')]

    def clean(self):
        super().clean()
        today = timezone.localdate()
        self.roll_number = (self.roll_number or '').strip()
        if self.date_of_birth:
            if self.date_of_birth > today:
                raise ValidationError({'date_of_birth': 'Date of birth cannot be in the future.'})
            age = today.year - self.date_of_birth.year - ((today.month, today.day) < (self.date_of_birth.month, self.date_of_birth.day))
            if age < 16:
                raise ValidationError({'date_of_birth': 'Student must be at least 16 years old.'})
        if self.admission_date and self.admission_date > today:
            raise ValidationError({'admission_date': 'Admission date cannot be in the future.'})
        if self.percentage is not None and (self.percentage < 0 or self.percentage > 100):
            raise ValidationError({'percentage': 'Percentage must be between 0 and 100.'})
        if self.department_id:
            department = Department.objects.filter(pk=self.department_id).first()
            if department and not department.is_active:
                existing_department_id = None
                if self.pk:
                    existing_department_id = Student.objects.filter(pk=self.pk).values_list('department_id', flat=True).first()
                if existing_department_id != department.pk:
                    raise ValidationError({'department': 'Only active departments can be selected.'})

    def save(self, *args, **kwargs):
        self.roll_number = (self.roll_number or '').strip()
        self.full_clean()
        return super().save(*args, **kwargs)

    def __str__(self):
        return f'{self.roll_number} - {self.first_name} {self.last_name}'
