from datetime import date, timedelta
from django.urls import reverse
from rest_framework.test import APITestCase
from rest_framework import status
from departments.models import Department
from students.models import Student

class DepartmentAPITestCase(APITestCase):
    def setUp(self):
        self.department = Department.objects.create(department_name='Computer Science', department_code='CSE', description='Computing', hod_name='Dr. Rao', email='cse@example.com', contact_number='9876543210', established_date=date.today()-timedelta(days=365), is_active=True)

    def department_payload(self, **changes):
        payload={'department_name':'Mechanical','department_code':'MECH','description':'Mechanical studies','hod_name':'Dr. Patel','email':'mech@example.com','contact_number':'9123456780','established_date':'2020-01-01','is_active':True}
        payload.update(changes)
        return payload

    def test_create_department_success(self):
        response=self.client.post('/api/departments/',self.department_payload(),format='json')
        self.assertEqual(response.status_code,status.HTTP_201_CREATED)

    def test_duplicate_department_name_code_and_email(self):
        payload=self.department_payload(department_name='Computer Science',department_code='CSE',email='cse@example.com')
        response=self.client.post('/api/departments/',payload,format='json')
        self.assertEqual(response.status_code,status.HTTP_400_BAD_REQUEST)

    def test_invalid_department_fields(self):
        response=self.client.post('/api/departments/',self.department_payload(contact_number='123',established_date=(date.today()+timedelta(days=1)).isoformat(),email='invalid'),format='json')
        self.assertEqual(response.status_code,status.HTTP_400_BAD_REQUEST)

    def test_department_search_and_filter(self):
        response=self.client.get('/api/departments/?search=CSE&is_active=true')
        self.assertEqual(response.status_code,status.HTTP_200_OK)
        self.assertEqual(len(response.json()),1)

    def test_department_cannot_be_deleted_with_student(self):
        Student.objects.create(roll_number='R001',first_name='Asha',last_name='Rai',email='asha@example.com',phone_number='9876501234',date_of_birth=date.today()-timedelta(days=20*365),gender='Female',address='Test address',admission_date=date.today(),course_name='BSc CS',percentage='85.50',student_status='Active',department=self.department)
        response=self.client.delete('/api/departments/'+str(self.department.id)+'/')
        self.assertIn(response.status_code,(status.HTTP_400_BAD_REQUEST,status.HTTP_409_CONFLICT))

class StudentAPITestCase(APITestCase):
    def setUp(self):
        self.department=Department.objects.create(department_name='Computer Science',department_code='CSE',hod_name='Dr. Rao',email='cse2@example.com',contact_number='9876543210',established_date='2020-01-01',is_active=True)
        self.other=Department.objects.create(department_name='Mechanical',department_code='MECH',hod_name='Dr. Patel',email='mech2@example.com',contact_number='9123456780',established_date='2020-01-01',is_active=True)

    def payload(self,**changes):
        payload={'roll_number':'R001','first_name':'Asha','last_name':'Rai','email':'asha@example.com','phone_number':'9876501234','date_of_birth':'2000-01-01','gender':'Female','address':'Test address','admission_date':'2024-06-01','course_name':'BSc CS','percentage':'85.50','student_status':'Active','department':self.department.id}
        payload.update(changes)
        return payload

    def test_valid_student_registration(self):
        response=self.client.post('/api/students/',self.payload(),format='json')
        self.assertEqual(response.status_code,status.HTTP_201_CREATED)

    def test_duplicate_roll_and_email(self):
        self.client.post('/api/students/',self.payload(),format='json')
        response=self.client.post('/api/students/',self.payload(email='another@example.com'),format='json')
        self.assertEqual(response.status_code,status.HTTP_400_BAD_REQUEST)

    def test_invalid_student_fields(self):
        response=self.client.post('/api/students/',self.payload(phone_number='12',date_of_birth=(date.today()+timedelta(days=1)).isoformat(),percentage='101'),format='json')
        self.assertEqual(response.status_code,status.HTTP_400_BAD_REQUEST)

    def test_age_below_16(self):
        response=self.client.post('/api/students/',self.payload(roll_number='R002',email='young@example.com',date_of_birth=(date.today()-timedelta(days=15*365)).isoformat()),format='json')
        self.assertEqual(response.status_code,status.HTTP_400_BAD_REQUEST)

    def test_inactive_department_assignment_and_transfer(self):
        self.department.is_active=False
        self.department.save()
        response=self.client.post('/api/students/',self.payload(),format='json')
        self.assertEqual(response.status_code,status.HTTP_400_BAD_REQUEST)

    def test_student_transfer_patch_and_delete(self):
        created=self.client.post('/api/students/',self.payload(),format='json')
        student_id=created.json()['id']
        response=self.client.patch('/api/students/'+str(student_id)+'/',{'department':self.other.id,'student_status':'Graduated'},format='json')
        self.assertEqual(response.status_code,status.HTTP_200_OK)
        response=self.client.delete('/api/students/'+str(student_id)+'/')
        self.assertEqual(response.status_code,status.HTTP_204_NO_CONTENT)

    def test_search_and_filters_dashboard(self):
        self.client.post('/api/students/',self.payload(),format='json')
        search=self.client.get('/api/students/?search=Asha')
        department=self.client.get('/api/students/?department='+str(self.department.id))
        status_filter=self.client.get('/api/students/?status=Active')
        dashboard=self.client.get('/api/dashboard/summary/')
        self.assertEqual(search.status_code,status.HTTP_200_OK)
        self.assertEqual(department.status_code,status.HTTP_200_OK)
        self.assertEqual(status_filter.status_code,status.HTTP_200_OK)
        self.assertEqual(dashboard.json()['total_students'],1)
        self.assertEqual(dashboard.json()['active_students'],1)
