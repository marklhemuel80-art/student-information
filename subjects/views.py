from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from .forms import SubjectForm
from .models import Subject


@login_required
def subject_list(request):
    queryset = Subject.objects.select_related('teacher').all().order_by('code')
    q = request.GET.get('q', '').strip()

    if q:
        queryset = queryset.filter(
            Q(code__icontains=q)
            | Q(name__icontains=q)
            | Q(teacher__first_name__icontains=q)
            | Q(teacher__middle_name__icontains=q)
            | Q(teacher__last_name__icontains=q)
        )

    paginator = Paginator(queryset, 10)
    page_obj = paginator.get_page(request.GET.get('page'))

    return render(request, 'subjects/subject_list.html', {
        'subjects': page_obj,
        'page_obj': page_obj,
        'q': q,
    })


@login_required
def subject_create(request):
    if request.method == 'POST':
        form = SubjectForm(request.POST)
        if form.is_valid():
            subject = form.save()
            messages.success(request, f"Subject {subject.code} added successfully.")
            return redirect('subjects:list')
    else:
        form = SubjectForm()
    return render(request, 'subjects/subject_form.html', {'form': form, 'title': 'Add Subject'})


@login_required
def subject_update(request, pk):
    subject = get_object_or_404(Subject, pk=pk)
    if request.method == 'POST':
        form = SubjectForm(request.POST, instance=subject)
        if form.is_valid():
            subject = form.save()
            messages.success(request, f"Subject {subject.code} updated successfully.")
            return redirect('subjects:list')
    else:
        form = SubjectForm(instance=subject)
    return render(request, 'subjects/subject_form.html', {'form': form, 'title': 'Update Subject'})


@login_required
def subject_delete(request, pk):
    subject = get_object_or_404(Subject, pk=pk)
    if request.method == 'POST':
        code = subject.code
        subject.delete()
        messages.success(request, f"Subject {code} deleted.")
        return redirect('subjects:list')
    return render(request, 'subjects/subject_confirm_delete.html', {'subject': subject})
