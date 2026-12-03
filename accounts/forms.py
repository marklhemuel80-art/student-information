from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.core.validators import MinLengthValidator


class RegisterForm(UserCreationForm):
    # Same rules as Student/Teacher: first name min 2, last name min 3.
    # (Django's built-in User has no middle-name field.)
    class Meta(UserCreationForm.Meta):
        model = User
        fields = ('username', 'first_name', 'last_name', 'email')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['first_name'].validators.append(MinLengthValidator(2))
        self.fields['last_name'].validators.append(MinLengthValidator(3))

    def clean_first_name(self):
        return self.cleaned_data.get('first_name', '').strip()

    def clean_last_name(self):
        return self.cleaned_data.get('last_name', '').strip()

    def clean_email(self):
        email = self.cleaned_data.get('email', '').strip().lower()

        if email and User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError("An account with this email already exists.")

        return email
