from django.core.validators import MinLengthValidator
from django.db import models


class Teacher(models.Model):
    ID_PREFIX = '23-TC-'

    # Min/max lengths for the name fields (used by the model validators and the form).
    FIRST_NAME_MIN, FIRST_NAME_MAX = 2, 50
    MIDDLE_NAME_MIN, MIDDLE_NAME_MAX = 1, 50
    LAST_NAME_MIN, LAST_NAME_MAX = 3, 50

    employee_id = models.CharField(max_length=20, unique=True, blank=True)
    first_name = models.CharField(
        max_length=FIRST_NAME_MAX,
        validators=[MinLengthValidator(FIRST_NAME_MIN)],
    )
    # Optional: NULL when the teacher has no middle name (and for all pre-existing rows).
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
    # Unique, but optional. Missing emails are stored as NULL (not ''), so
    # many teachers can have no email without breaking the unique constraint.
    email = models.EmailField(unique=True, null=True, blank=True)
    department = models.CharField(max_length=100)

    class Meta:
        ordering = ['last_name', 'first_name']

    @property
    def full_name(self):
        """First, middle and last name shown together: 'Ana Maria Reyes'."""
        parts = [self.first_name, self.middle_name, self.last_name]
        return ' '.join(p for p in parts if p)

    @classmethod
    def generate_next_id(cls):
        existing_ids = cls.objects.filter(
            employee_id__startswith=cls.ID_PREFIX
        ).values_list('employee_id', flat=True)

        max_num = 0
        for eid in existing_ids:
            suffix = eid[len(cls.ID_PREFIX):]
            if suffix.isdigit():
                max_num = max(max_num, int(suffix))

        return f"{cls.ID_PREFIX}{max_num + 1:04d}"

    def save(self, *args, **kwargs):
        if not self.employee_id or not self.employee_id.strip():
            self.employee_id = self.generate_next_id()
        else:
            self.employee_id = self.employee_id.strip()

        # Blank -> NULL so the unique constraints behave.
        self.middle_name = (self.middle_name or '').strip() or None
        self.email = (self.email or '').strip().lower() or None
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.employee_id} - {self.full_name}"
