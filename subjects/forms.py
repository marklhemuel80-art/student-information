from django import forms

from .models import Subject


class SubjectForm(forms.ModelForm):
    class Meta:
        model = Subject
        fields = ['code', 'name', 'units', 'teacher']

    def clean_code(self):
        code = self.cleaned_data['code'].strip().upper()

        existing = Subject.objects.filter(code__iexact=code)
        if self.instance.pk:
            existing = existing.exclude(pk=self.instance.pk)

        if existing.exists():
            raise forms.ValidationError("This subject code already exists.")

        return code

    def clean_units(self):
        units = self.cleaned_data['units']

        if units < 1:
            raise forms.ValidationError("A subject must have at least 1 unit.")

        return units
