from django import forms

from .models import Student


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = [
            'student_id',
            'first_name',
            'middle_name',
            'last_name',
            'email',
            'course',
            'year_level',
            'address',
        ]
        labels = {'student_id': 'Student ID'}
        help_texts = {
            'student_id': 'Auto-generated (e.g., 23-SC-0001) if left blank, or enter a custom ID.',
            'first_name': f'{Student.FIRST_NAME_MIN}-{Student.FIRST_NAME_MAX} characters.',
            'middle_name': f'Optional. Up to {Student.MIDDLE_NAME_MAX} characters.',
            'last_name': f'{Student.LAST_NAME_MIN}-{Student.LAST_NAME_MAX} characters.',
        }
        widgets = {
            'student_id': forms.TextInput(attrs={'placeholder': 'e.g., 23-SC-0001'}),
            'course': forms.TextInput(attrs={'list': 'course-options', 'placeholder': 'e.g., BSIT, BSCS'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if not self.instance.pk and not self.is_bound:
            self.initial.setdefault('student_id', Student.generate_next_id())

    def clean_student_id(self):
        student_id = self.cleaned_data.get('student_id', '').strip()
        if not student_id:
            return ''

        existing_student = Student.objects.filter(student_id__iexact=student_id)
        if self.instance.pk:
            existing_student = existing_student.exclude(pk=self.instance.pk)

        if existing_student.exists():
            raise forms.ValidationError("This student ID is already registered.")

        return student_id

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
            raise forms.ValidationError("This field is required.")

        existing = Student.objects.filter(email__iexact=email)
        if self.instance.pk:
            existing = existing.exclude(pk=self.instance.pk)

        if existing.exists():
            raise forms.ValidationError("This email is already registered to another student.")

        return email

    def clean_year_level(self):
        year_level = self.cleaned_data['year_level']

        if year_level < 1 or year_level > 4:
            raise forms.ValidationError("Year level must be between 1 and 4.")

        return year_level
