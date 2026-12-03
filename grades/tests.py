from decimal import Decimal

from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from enrollment.models import Enrollment
from students.models import Student
from subjects.models import Subject
from .models import Grade


class GradeTests(TestCase):
    def setUp(self):
        self.client.force_login(User.objects.create_user('tester', password='pass12345'))
        student = Student.objects.create(student_id='S1', first_name='A', last_name='B', course='BSIT')
        subject = Subject.objects.create(code='ELEC4', name='Web 2')
        self.enrollment = Enrollment.objects.create(
            student=student, subject=subject, school_year='2026-2027', semester='1st')

    def test_add_grade_computes_average_and_remarks(self):
        self.client.post(reverse('grades:add'), {
            'enrollment': self.enrollment.pk, 'prelim': 80, 'midterm': 85, 'final': 90})
        grade = Grade.objects.get()
        self.assertEqual(grade.average, Decimal('85.00'))
        self.assertEqual(grade.remarks, 'Passed')

    def test_score_above_100_rejected(self):
        self.client.post(reverse('grades:add'), {
            'enrollment': self.enrollment.pk, 'prelim': 101, 'midterm': 85, 'final': 90})
        self.assertEqual(Grade.objects.count(), 0)
