"""Role-based data scoping: each role only sees the records that belong to it."""
from enrollment.models import Enrollment
from grades.models import Grade
from students.models import Student
from subjects.models import Subject
from teachers.models import Teacher


def get_profile(user):
    if not user.is_authenticated:
        return None
    return getattr(user, 'profile', None)


def get_role(user):
    """'admin' (superusers always), 'teacher', 'student' or None."""
    if not user.is_authenticated:
        return None
    if user.is_superuser:
        return 'admin'
    profile = get_profile(user)
    return profile.role if profile else None


def students_for(user):
    role, profile = get_role(user), get_profile(user)
    qs = Student.objects.all()
    if role == 'admin':
        return qs
    if role == 'teacher' and profile.teacher_id:
        return qs.filter(enrollments__subject__teacher_id=profile.teacher_id).distinct()
    if role == 'student' and profile.student_id:
        return qs.filter(pk=profile.student_id)
    return qs.none()


def teachers_for(user):
    role, profile = get_role(user), get_profile(user)
    qs = Teacher.objects.all()
    if role == 'admin':
        return qs
    if role == 'teacher' and profile.teacher_id:
        return qs.filter(pk=profile.teacher_id)
    if role == 'student' and profile.student_id:
        return qs.filter(subjects__enrollments__student_id=profile.student_id).distinct()
    return qs.none()


def subjects_for(user):
    role, profile = get_role(user), get_profile(user)
    qs = Subject.objects.select_related('teacher')
    if role == 'admin':
        return qs
    if role == 'teacher' and profile.teacher_id:
        return qs.filter(teacher_id=profile.teacher_id)
    if role == 'student' and profile.student_id:
        return qs.filter(enrollments__student_id=profile.student_id).distinct()
    return qs.none()


def enrollments_for(user):
    role, profile = get_role(user), get_profile(user)
    qs = Enrollment.objects.select_related('student', 'subject', 'subject__teacher')
    if role == 'admin':
        return qs
    if role == 'teacher' and profile.teacher_id:
        return qs.filter(subject__teacher_id=profile.teacher_id)
    if role == 'student' and profile.student_id:
        return qs.filter(student_id=profile.student_id)
    return qs.none()


def grades_for(user):
    role, profile = get_role(user), get_profile(user)
    qs = Grade.objects.select_related(
        'enrollment__student', 'enrollment__subject', 'enrollment__subject__teacher'
    )
    if role == 'admin':
        return qs
    if role == 'teacher' and profile.teacher_id:
        return qs.filter(enrollment__subject__teacher_id=profile.teacher_id)
    if role == 'student' and profile.student_id:
        return qs.filter(enrollment__student_id=profile.student_id)
    return qs.none()
