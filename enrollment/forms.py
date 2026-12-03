import re

from django import forms

from .models import Enrollment


class EnrollmentForm(forms.ModelForm):
    class Meta:
        model = Enrollment
        fields = ['student', 'subject', 'school_year', 'semester']

    def clean_school_year(self):
        school_year = self.cleaned_data['school_year'].strip()

        match = re.fullmatch(r'(\d{4})-(\d{4})', school_year)
        if not match:
            raise forms.ValidationError("Use the format 2026-2027.")

        start, end = int(match.group(1)), int(match.group(2))
        if end != start + 1:
            raise forms.ValidationError("The school year must span two consecutive years, e.g. 2026-2027.")

        return school_year

    def clean(self):
        cleaned = super().clean()
        student = cleaned.get('student')
        subject = cleaned.get('subject')
        school_year = cleaned.get('school_year')
        semester = cleaned.get('semester')

        if student and subject and school_year and semester:
            duplicate = Enrollment.objects.filter(
                student=student, subject=subject,
                school_year=school_year, semester=semester,
            )
            if self.instance.pk:
                duplicate = duplicate.exclude(pk=self.instance.pk)
            if duplicate.exists():
                raise forms.ValidationError(
                    "This student is already enrolled in this subject for that term."
                )
        return cleaned
