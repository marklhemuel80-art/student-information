from django.core.validators import MinLengthValidator
from django.db import models


class Student(models.Model):
    ID_PREFIX = '23-SC-'

    # Min/max lengths for the name fields (used by the model validators and the form).
    FIRST_NAME_MIN, FIRST_NAME_MAX = 2, 100
    MIDDLE_NAME_MIN, MIDDLE_NAME_MAX = 1, 100
    LAST_NAME_MIN, LAST_NAME_MAX = 3, 100

    student_id = models.CharField(max_length=20, unique=True, blank=True)
    first_name = models.CharField(
        max_length=FIRST_NAME_MAX,
        validators=[MinLengthValidator(FIRST_NAME_MIN)],
    )
    # Optional: NULL when the student has no middle name (and for all pre-existing rows).
    middle_name = models.CharField(
        max_length=MIDDLE_NAME_MAX,
        null=True,
        blank=True,
        validators=[MinLengthValidator(MIDDLE_NAME_MIN)],
    )
    last_name = models.CharField(
        max_length=LAST_NAME_MAX,
        validators=[MinLengthValidator(LAST_NAME_MIN)],
    )
    # Unique. Still required in the form (blank=False); null=True only so that
    # old rows with an empty email can become NULL instead of clashing on unique.
    email = models.EmailField(unique=True, null=True)
    course = models.CharField(max_length=100)
    year_level = models.IntegerField(default=1)
    address = models.CharField(max_length=255, blank=True)

    @property
    def full_name(self):
        """First, middle and last name shown together: 'John Michael Santos'."""
        parts = [self.first_name, self.middle_name, self.last_name]
        return ' '.join(p for p in parts if p)

    @classmethod
    def generate_next_id(cls):
        existing_ids = cls.objects.filter(
            student_id__startswith=cls.ID_PREFIX
        ).values_list('student_id', flat=True)

        max_num = 0
        for sid in existing_ids:
            suffix = sid[len(cls.ID_PREFIX):]
            if suffix.isdigit():
                max_num = max(max_num, int(suffix))

        return f"{cls.ID_PREFIX}{max_num + 1:04d}"

    def save(self, *args, **kwargs):
        if not self.student_id or not self.student_id.strip():
            self.student_id = self.generate_next_id()
        else:
            self.student_id = self.student_id.strip()

        # Blank -> NULL so the unique constraint and optional field behave.
        self.middle_name = (self.middle_name or '').strip() or None
        self.email = (self.email or '').strip().lower() or None
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.student_id} - {self.full_name}"
