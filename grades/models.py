from decimal import Decimal

from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models

PERCENT = [MinValueValidator(0), MaxValueValidator(100)]
PASSING = Decimal('75')


class Grade(models.Model):
    enrollment = models.OneToOneField(
        'enrollment.Enrollment', on_delete=models.CASCADE, related_name='grade'
    )
    prelim = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True, validators=PERCENT)
    midterm = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True, validators=PERCENT)
    final = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True, validators=PERCENT)

    def __str__(self):
        return f"{self.enrollment} -> {self.average}"

    @property
    def average(self):
        scores = [self.prelim, self.midterm, self.final]
        if any(s is None for s in scores):
            return None
        return (sum(scores) / 3).quantize(Decimal('0.01'))

    @property
    def remarks(self):
        avg = self.average
        if avg is None:
            return 'Incomplete'
        return 'Passed' if avg >= PASSING else 'Failed'
