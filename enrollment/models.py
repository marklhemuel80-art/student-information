from django.db import models


class Enrollment(models.Model):
    SEMESTERS = [
        ('1st', '1st Semester'),
        ('2nd', '2nd Semester'),
        ('Summer', 'Summer'),
    ]

    student = models.ForeignKey(
        'student.Student', on_delete=models.CASCADE, related_name='enrollments'
    )
    subject = models.ForeignKey(
        'subjects.Subject', on_delete=models.CASCADE, related_name='enrollments'
    )
    school_year = models.CharField(max_length=9, help_text='Example: 2026-2027')
    semester = models.CharField(max_length=10, choices=SEMESTERS)
    date_enrolled = models.DateField(auto_now_add=True)

    class Meta:
        ordering = ['-school_year', 'semester', 'student__last_name']
        constraints = [
            models.UniqueConstraint(
                fields=['student', 'subject', 'school_year', 'semester'],
                name='unique_enrollment_per_term',
            )
        ]

    def __str__(self):
        return f"{self.student.student_id} - {self.subject.code} ({self.school_year} {self.semester})"
