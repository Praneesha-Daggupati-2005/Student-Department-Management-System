from django.db import models
from django.core.validators import RegexValidator
from django.core.exceptions import ValidationError
from django.utils import timezone

phone_validator = RegexValidator(r'^\d{10}$', 'Exactly 10 digits are required.')

class Department(models.Model):
    department_name = models.CharField(max_length=100, unique=True)
    department_code = models.CharField(max_length=10, unique=True)
    description = models.TextField(blank=True)
    hod_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    contact_number = models.CharField(max_length=10, validators=[phone_validator])
    established_date = models.DateField()
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ('department_name',)

    def clean(self):
        super().clean()
        self.department_name = (self.department_name or '').strip()
        self.department_code = (self.department_code or '').strip().upper()
        self.hod_name = (self.hod_name or '').strip()
        if self.established_date and self.established_date > timezone.localdate():
            raise ValidationError({'established_date': 'Established date cannot be in the future.'})

    def save(self, *args, **kwargs):
        self.department_name = (self.department_name or '').strip()
        self.department_code = (self.department_code or '').strip().upper()
        self.full_clean()
        return super().save(*args, **kwargs)

    def __str__(self):
        return f'{self.department_code} - {self.department_name}'

# Create your models here.
