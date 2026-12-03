from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import Teacher

VALID = {'employee_id': 'T-001', 'first_name': 'Ana', 'last_name': 'Reyes',
         'email': 'ana@example.com', 'department': 'IT'}


class TeacherCrudTests(TestCase):
    def setUp(self):
        self.client.force_login(User.objects.create_user('tester', password='pass12345'))

    def test_add_update_delete(self):
        self.client.post(reverse('teachers:add'), VALID)
        t = Teacher.objects.get(employee_id='T-001')
        self.client.post(reverse('teachers:edit', args=[t.pk]), {**VALID, 'department': 'CS'})
        t.refresh_from_db()
        self.assertEqual(t.department, 'CS')
        self.client.post(reverse('teachers:delete', args=[t.pk]))
        self.assertFalse(Teacher.objects.exists())

    def test_duplicate_employee_id_rejected(self):
        Teacher.objects.create(**VALID)
        self.client.post(reverse('teachers:add'), VALID)
        self.assertEqual(Teacher.objects.count(), 1)


class TeacherFieldRuleTests(TestCase):
    def setUp(self):
        self.client.force_login(User.objects.create_user('tester2', password='pass12345'))
        self.url = reverse('teachers:add')

    def post(self, **over):
        return self.client.post(self.url, {**VALID, 'employee_id': '', **over})

    def test_email_must_be_unique(self):
        self.post()
        self.post(first_name='Bea', email='ANA@example.com')  # same email, different case
        self.assertEqual(Teacher.objects.count(), 1)

    def test_blank_email_allowed_for_many_teachers(self):
        self.post(email='')
        self.post(first_name='Bea', email='')
        self.assertEqual(Teacher.objects.count(), 2)
        self.assertFalse(Teacher.objects.exclude(email=None).exists())

    def test_name_lengths(self):
        self.post(first_name='A')          # min 2
        self.post(last_name='Li')          # min 3
        self.post(first_name='A' * 51)     # max 50
        self.assertEqual(Teacher.objects.count(), 0)
        self.post(first_name='Al', last_name='Lim')
        self.assertEqual(Teacher.objects.count(), 1)

    def test_middle_name_optional_stored_as_null(self):
        self.post(middle_name='')
        self.assertIsNone(Teacher.objects.get().middle_name)

    def test_full_name_display(self):
        t = Teacher(first_name='Ana', middle_name='Maria', last_name='Reyes')
        self.assertEqual(t.full_name, 'Ana Maria Reyes')
        t.middle_name = None
        self.assertEqual(t.full_name, 'Ana Reyes')
