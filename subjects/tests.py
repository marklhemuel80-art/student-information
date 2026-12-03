from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import Subject


class SubjectCrudTests(TestCase):
    def setUp(self):
        self.client.force_login(User.objects.create_user('tester', password='pass12345'))

    def test_add_and_duplicate_code(self):
        data = {'code': 'elec4', 'name': 'Web 2', 'units': 3}
        self.client.post(reverse('subjects:add'), data)
        self.assertEqual(Subject.objects.get().code, 'ELEC4')
        self.client.post(reverse('subjects:add'), data)
        self.assertEqual(Subject.objects.count(), 1)

    def test_units_must_be_positive(self):
        self.client.post(reverse('subjects:add'), {'code': 'X1', 'name': 'X', 'units': 0})
        self.assertEqual(Subject.objects.count(), 0)
