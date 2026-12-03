from .scope import get_role

LABELS = {'admin': 'Admin', 'teacher': 'Teacher', 'student': 'Student'}


def role_context(request):
    """Makes the user's role available in every template."""
    user = getattr(request, 'user', None)
    role = get_role(user) if user is not None else None
    return {
        'user_role': role,
        'user_role_label': LABELS.get(role, 'No role'),
        'is_admin': role == 'admin',
        'is_teacher': role == 'teacher',
        'is_student': role == 'student',
        'can_grade': role in ('admin', 'teacher'),
    }
