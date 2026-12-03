from django import forms

from .models import Teacher


class TeacherForm(forms.ModelForm):
    class Meta:
        model = Teacher
        fields = ['employee_id', 'first_name', 'middle_name', 'last_name', 'email', 'department']
        labels = {'employee_id': 'Employee / Teacher ID'}
        help_texts = {
            'employee_id': 'Auto-generated (e.g., 23-TC-0001) if left blank, or enter a custom ID.',
            'first_name': f'{Teacher.FIRST_NAME_MIN}-{Teacher.FIRST_NAME_MAX} characters.',
            'middle_name': f'Optional. Up to {Teacher.MIDDLE_NAME_MAX} characters.',
            'last_name': f'{Teacher.LAST_NAME_MIN}-{Teacher.LAST_NAME_MAX} characters.',
        }
        widgets = {
            'employee_id': forms.TextInput(attrs={'placeholder': 'e.g., 23-TC-0001'}),
            'department': forms.TextInput(attrs={'list': 'department-options', 'placeholder': 'e.g., IT, CS, Education'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if not self.instance.pk and not self.is_bound:
            self.initial.setdefault('employee_id', Teacher.generate_next_id())

    def clean_employee_id(self):
        employee_id = self.cleaned_data.get('employee_id', '').strip()
        if not employee_id:
            return ''

        existing = Teacher.objects.filter(employee_id__iexact=employee_id)
        if self.instance.pk:
            existing = existing.exclude(pk=self.instance.pk)

        if existing.exists():
            raise forms.ValidationError("This employee ID is already registered.")

        return employee_id

    def clean_first_name(self):
        return self.cleaned_data['first_name'].strip()

    def clean_last_name(self):
        return self.cleaned_data['last_name'].strip()

    def clean_middle_name(self):
        # Optional; empty becomes None (NULL in the database).
        return (self.cleaned_data.get('middle_name') or '').strip() or None

    def clean_email(self):
        email = (self.cleaned_data.get('email') or '').strip().lower()
        if not email:
            return None

        existing = Teacher.objects.filter(email__iexact=email)
        if self.instance.pk:
            existing = existing.exclude(pk=self.instance.pk)

        if existing.exists():
            raise forms.ValidationError("This email is already registered to another teacher.")

        return email
