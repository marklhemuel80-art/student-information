from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from .forms import TeacherForm
from .models import Teacher


@login_required
def teacher_list(request):
    queryset = Teacher.objects.all().order_by('last_name', 'first_name')
    q = request.GET.get('q', '').strip()
    selected_department = request.GET.get('department', '').strip()

    if q:
        queryset = queryset.filter(
            Q(employee_id__icontains=q)
            | Q(first_name__icontains=q)
            | Q(middle_name__icontains=q)
            | Q(last_name__icontains=q)
            | Q(email__icontains=q)
            | Q(department__icontains=q)
        )

    if selected_department:
        queryset = queryset.filter(department__iexact=selected_department)

    departments = sorted(
        set(
            Teacher.objects.exclude(department='')
            .values_list('department', flat=True)
            .distinct()
        )
    )

    paginator = Paginator(queryset, 10)
    page_obj = paginator.get_page(request.GET.get('page'))

    return render(request, 'teachers/teacher_list.html', {
        'teachers': page_obj,
        'page_obj': page_obj,
        'q': q,
        'departments': departments,
        'selected_department': selected_department,
    })


@login_required
def teacher_create(request):
    if request.method == 'POST':
        form = TeacherForm(request.POST)
        if form.is_valid():
            teacher = form.save()
            messages.success(request, f"Teacher {teacher.employee_id} added successfully.")
            return redirect('teachers:list')
    else:
        form = TeacherForm()
    return render(request, 'teachers/teacher_form.html', {'form': form, 'title': 'Add Teacher'})


@login_required
def teacher_update(request, pk):
    teacher = get_object_or_404(Teacher, pk=pk)
    if request.method == 'POST':
        form = TeacherForm(request.POST, instance=teacher)
        if form.is_valid():
            teacher = form.save()
            messages.success(request, f"Teacher {teacher.employee_id} updated successfully.")
            return redirect('teachers:list')
    else:
        form = TeacherForm(instance=teacher)
    return render(request, 'teachers/teacher_form.html', {'form': form, 'title': 'Update Teacher'})


@login_required
def teacher_delete(request, pk):
    teacher = get_object_or_404(Teacher, pk=pk)
    if request.method == 'POST':
        eid = teacher.employee_id
        teacher.delete()
        messages.success(request, f"Teacher {eid} deleted.")
        return redirect('teachers:list')
    return render(request, 'teachers/teacher_confirm_delete.html', {'teacher': teacher})
