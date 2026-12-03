from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from students.models import Student
from .forms import GradeForm
from .models import Grade


@login_required
def grade_list(request):
    queryset = Grade.objects.all().select_related('enrollment__student', 'enrollment__subject').order_by('enrollment__student__last_name')
    q = request.GET.get('q', '').strip()
    selected_course = request.GET.get('course', '').strip()

    if q:
        queryset = queryset.filter(
            Q(enrollment__student__student_id__icontains=q)
            | Q(enrollment__student__first_name__icontains=q)
            | Q(enrollment__student__middle_name__icontains=q)
            | Q(enrollment__student__last_name__icontains=q)
            | Q(enrollment__subject__code__icontains=q)
            | Q(enrollment__subject__name__icontains=q)
        )

    if selected_course:
        queryset = queryset.filter(enrollment__student__course__iexact=selected_course)

    courses = sorted(
        set(
            Student.objects.exclude(course='')
            .values_list('course', flat=True)
            .distinct()
        )
    )

    paginator = Paginator(queryset, 10)
    page_obj = paginator.get_page(request.GET.get('page'))

    return render(request, 'grades/grade_list.html', {
        'grades': page_obj,
        'page_obj': page_obj,
        'q': q,
        'courses': courses,
        'selected_course': selected_course,
    })


@login_required
def grade_create(request):
    if request.method == 'POST':
        form = GradeForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Grade saved successfully.")
            return redirect('grades:list')
    else:
        form = GradeForm()
    return render(request, 'grades/grade_form.html', {'form': form, 'title': 'Add Grade'})


@login_required
def grade_update(request, pk):
    grade = get_object_or_404(Grade, pk=pk)
    if request.method == 'POST':
        form = GradeForm(request.POST, instance=grade)
        if form.is_valid():
            form.save()
            messages.success(request, "Grade updated successfully.")
            return redirect('grades:list')
    else:
        form = GradeForm(instance=grade)
    return render(request, 'grades/grade_form.html', {'form': form, 'title': 'Update Grade'})


@login_required
def grade_delete(request, pk):
    grade = get_object_or_404(Grade, pk=pk)
    if request.method == 'POST':
        grade.delete()
        messages.success(request, "Grade deleted.")
        return redirect('grades:list')
    return render(request, 'grades/grade_confirm_delete.html', {'grade': grade})
