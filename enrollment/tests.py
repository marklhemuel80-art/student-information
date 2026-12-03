from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from students.models import Student
from subjects.models import Subject
from .models import Enrollment


class EnrollmentTests(TestCase):
    def setUp(self):
        self.client.force_login(User.objects.create_user('tester', password='pass12345'))
        self.student = Student.objects.create(student_id='S1', first_name='A', last_name='B', course='BSIT')
        self.subject = Subject.objects.create(code='ELEC4', name='Web 2')
        self.data = {'student': self.student.pk, 'subject': self.subject.pk,
                     'school_year': '2026-2027', 'semester': '1st'}

    def test_enroll_and_reject_duplicate(self):
        self.client.post(reverse('enrollment:add'), self.data)
        self.client.post(reverse('enrollment:add'), self.data)
        self.assertEqual(Enrollment.objects.count(), 1)

    def test_bad_school_year_rejected(self):
        self.client.post(reverse('enrollment:add'), {**self.data, 'school_year': '2026-2028'})
        self.assertEqual(Enrollment.objects.count(), 0)
