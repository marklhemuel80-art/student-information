from django.apps import AppConfig


class StudentsConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'students'
    # Keep the original app label so the existing table (student_student)
    # and migration history in PostgreSQL keep working after the folder rename.
    label = 'student'
