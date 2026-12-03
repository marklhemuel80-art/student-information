from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse


class AccountTests(TestCase):
    def test_register_creates_user_and_logs_in(self):
        response = self.client.post(reverse('accounts:register'), {
            'username': 'newuser', 'password1': 'Str0ng-pass-123', 'password2': 'Str0ng-pass-123'})
        self.assertRedirects(response, reverse('students:list'))
        self.assertTrue(User.objects.filter(username='newuser').exists())

    def test_login_page_renders_with_crispy_form(self):
        self.assertContains(self.client.get(reverse('accounts:login')), 'form-control')


class RegisterRuleTests(TestCase):
    BASE = {'username': 'u1', 'password1': 'Str0ng-pass-123', 'password2': 'Str0ng-pass-123',
            'first_name': 'Ana', 'last_name': 'Reyes', 'email': 'ana@example.com'}

    def test_duplicate_email_rejected(self):
        self.client.post(reverse('accounts:register'), self.BASE)
        self.client.logout()
        self.client.post(reverse('accounts:register'), {**self.BASE, 'username': 'u2', 'email': 'ANA@example.com'})
        self.assertEqual(User.objects.count(), 1)

    def test_name_lengths(self):
        self.client.post(reverse('accounts:register'), {**self.BASE, 'first_name': 'A'})
        self.client.post(reverse('accounts:register'), {**self.BASE, 'last_name': 'Li'})
        self.assertEqual(User.objects.count(), 0)
