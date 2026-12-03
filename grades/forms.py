from django import forms

from .models import Grade


class GradeForm(forms.ModelForm):
    class Meta:
        model = Grade
        fields = ['enrollment', 'prelim', 'midterm', 'final']
        help_texts = {
            'prelim': 'Score from 0 to 100. Leave blank if not yet graded.',
        }
