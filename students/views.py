from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Q
from django.db.models.functions import Length
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render

from .forms import StudentForm
from .models import Student

DEFAULT_COURSES = ['BSIT', 'BSCS', 'BSIS', 'BSED', 'BSBA']


def home(request):
    return HttpResponse("Welcome to the Student Management System!")


def about(request):
    return HttpResponse("This is the About Page.")


@login_required
def student_list(request):
    queryset = Student.objects.all().order_by(Length('student_id'), 'student_id')

    q = request.GET.get('q', '').strip()
    selected_course = request.GET.get('course', '').strip()

    if q:
        queryset = queryset.filter(
            Q(student_id__icontains=q)
            | Q(first_name__icontains=q)
            | Q(middle_name__icontains=q)
            | Q(last_name__icontains=q)
            | Q(email__icontains=q)
            | Q(course__icontains=q)
        )

    if selected_course:
        queryset = queryset.filter(course__iexact=selected_course)

    db_courses = list(
        Student.objects.exclude(course='')
        .values_list('course', flat=True)
        .distinct()
    )
    courses = sorted(set(DEFAULT_COURSES + db_courses))

    paginator = Paginator(queryset, 10)
    page_obj = paginator.get_page(request.GET.get('page'))

    return render(request, 'students/student_list.html', {
        'students': page_obj,
        'page_obj': page_obj,
        'q': q,
        'courses': courses,
        'selected_course': selected_course,
    })


@login_required
def student_create(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            student = form.save()
            messages.success(request, f"Student {student.student_id} added successfully.")
            return redirect('students:list')
    else:
        form = StudentForm()
    return render(request, 'students/student_form.html', {'form': form, 'title': 'Add Student'})


@login_required
def student_update(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            student = form.save()
            messages.success(request, f"Student {student.student_id} updated successfully.")
            return redirect('students:list')
    else:
        form = StudentForm(instance=student)
    return render(request, 'students/student_form.html', {'form': form, 'title': 'Update Student'})


@login_required
def student_delete(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        sid = student.student_id
        student.delete()
        messages.success(request, f"Student {sid} deleted.")
        return redirect('students:list')
    return render(request, 'students/student_confirm_delete.html', {'student': student})
