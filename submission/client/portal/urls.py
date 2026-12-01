from django.urls import path
from . import views
urlpatterns=[
 path('',views.dashboard,name='dashboard'),
 path('departments/',views.departments,name='departments'),
 path('departments/add/',views.department_form,name='department_add'),
 path('departments/<int:pk>/edit/',views.department_form,name='department_edit'),
 path('departments/<int:pk>/view/',views.department_form,name='department_view'),
 path('students/',views.students,name='students'),
 path('students/add/',views.student_form,name='student_add'),
 path('students/<int:pk>/edit/',views.student_form,name='student_edit'),
 path('students/<int:pk>/view/',views.student_form,name='student_view'),
]
