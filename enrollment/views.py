from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from students.models import Student
from .forms import EnrollmentForm
from .models import Enrollment


@login_required
def enrollment_list(request):
    queryset = Enrollment.objects.all().select_related('student', 'subject')
    q = request.GET.get('q', '').strip()
    selected_course = request.GET.get('course', '').strip()

    if q:
        queryset = queryset.filter(
            Q(student__student_id__icontains=q)
            | Q(student__first_name__icontains=q)
            | Q(student__middle_name__icontains=q)
            | Q(student__last_name__icontains=q)
            | Q(subject__code__icontains=q)
            | Q(subject__name__icontains=q)
            | Q(school_year__icontains=q)
        )

    if selected_course:
        queryset = queryset.filter(student__course__iexact=selected_course)

    courses = sorted(
        set(
            Student.objects.exclude(course='')
            .values_list('course', flat=True)
            .distinct()
        )
    )

    paginator = Paginator(queryset, 10)
    page_obj = paginator.get_page(request.GET.get('page'))

    return render(request, 'enrollment/enrollment_list.html', {
        'enrollments': page_obj,
        'page_obj': page_obj,
        'q': q,
        'courses': courses,
        'selected_course': selected_course,
    })


@login_required
def enrollment_create(request):
    if request.method == 'POST':
        form = EnrollmentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Enrollment record added successfully.")
            return redirect('enrollment:list')
    else:
        form = EnrollmentForm()
    return render(request, 'enrollment/enrollment_form.html', {'form': form, 'title': 'Add Enrollment'})


@login_required
def enrollment_update(request, pk):
    enrollment = get_object_or_404(Enrollment, pk=pk)
    if request.method == 'POST':
        form = EnrollmentForm(request.POST, instance=enrollment)
        if form.is_valid():
            form.save()
            messages.success(request, "Enrollment record updated successfully.")
            return redirect('enrollment:list')
    else:
        form = EnrollmentForm(instance=enrollment)
    return render(request, 'enrollment/enrollment_form.html', {'form': form, 'title': 'Update Enrollment'})


@login_required
def enrollment_delete(request, pk):
    enrollment = get_object_or_404(Enrollment, pk=pk)
    if request.method == 'POST':
        enrollment.delete()
        messages.success(request, "Enrollment record deleted.")
        return redirect('enrollment:list')
    return render(request, 'enrollment/enrollment_confirm_delete.html', {'enrollment': enrollment})
