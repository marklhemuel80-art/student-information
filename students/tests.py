from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import Student

VALID = {
    'student_id': '2026-001', 'first_name': 'John', 'last_name': 'Santos',
    'email': 'john@example.com', 'course': 'BSIT', 'year_level': 3, 'address': '',
}


class StudentCrudTests(TestCase):
    def setUp(self):
        self.client.force_login(User.objects.create_user('tester', password='pass12345'))

    def test_list_requires_login(self):
        self.client.logout()
        self.assertEqual(self.client.get(reverse('students:list')).status_code, 302)

    def test_add_student(self):
        self.client.post(reverse('students:add'), VALID)
        self.assertTrue(Student.objects.filter(student_id='2026-001').exists())

    def test_view_students(self):
        Student.objects.create(**VALID)
        self.assertContains(self.client.get(reverse('students:list')), 'Santos')

    def test_update_student(self):
        s = Student.objects.create(**VALID)
        self.client.post(reverse('students:edit', args=[s.pk]), {**VALID, 'course': 'BSCS'})
        s.refresh_from_db()
        self.assertEqual(s.course, 'BSCS')

    def test_delete_student(self):
        s = Student.objects.create(**VALID)
        self.client.post(reverse('students:delete', args=[s.pk]))
        self.assertFalse(Student.objects.exists())

    def test_cancel_delete_keeps_record(self):
        s = Student.objects.create(**VALID)
        self.client.get(reverse('students:delete', args=[s.pk]))
        self.assertTrue(Student.objects.filter(pk=s.pk).exists())

    def test_empty_fields_rejected(self):
        response = self.client.post(reverse('students:add'), {})
        self.assertEqual(Student.objects.count(), 0)
        self.assertContains(response, 'This field is required')

    def test_invalid_email_rejected(self):
        self.client.post(reverse('students:add'), {**VALID, 'email': 'not-an-email'})
        self.assertEqual(Student.objects.count(), 0)

    def test_duplicate_id_rejected(self):
        Student.objects.create(**VALID)
        self.client.post(reverse('students:add'), {**VALID, 'first_name': 'Jane'})
        self.assertEqual(Student.objects.count(), 1)

    def test_invalid_year_level_rejected(self):
        response = self.client.post(reverse('students:add'), {**VALID, 'year_level': 9})
        self.assertContains(response, 'Year level must be between 1 and 4.')
        self.assertEqual(Student.objects.count(), 0)


class StudentFieldRuleTests(TestCase):
    def setUp(self):
        self.client.force_login(User.objects.create_user('tester2', password='pass12345'))
        self.url = reverse('students:add')

    def post(self, **over):
        return self.client.post(self.url, {**VALID, 'student_id': '', **over})

    def test_email_must_be_unique(self):
        self.post()
        self.post(first_name='Jane', email='JOHN@example.com')
        self.assertEqual(Student.objects.count(), 1)

    def test_email_required(self):
        self.post(email='')
        self.assertEqual(Student.objects.count(), 0)

    def test_name_lengths(self):
        self.post(first_name='J')
        self.post(last_name='Li')
        self.post(email='a@example.com', first_name='J' * 101)
        self.assertEqual(Student.objects.count(), 0)
        self.post(first_name='Jo', last_name='Lim')
        self.assertEqual(Student.objects.count(), 1)

    def test_middle_name_optional_stored_as_null(self):
        self.post(middle_name='')
        self.assertIsNone(Student.objects.get().middle_name)

    def test_full_name_display(self):
        s = Student(first_name='John', middle_name='Michael', last_name='Santos')
        self.assertEqual(s.full_name, 'John Michael Santos')
        s.middle_name = None
        self.assertEqual(s.full_name, 'John Santos')
