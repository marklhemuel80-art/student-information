from django.contrib import admin
from django.urls import path, include
from django.views.generic import RedirectView

urlpatterns = [
    path('', RedirectView.as_view(pattern_name='students:list', permanent=False), name='root'),
    path('admin/', admin.site.urls),
    path('students/', include('students.urls')),
    path('teachers/', include('teachers.urls')),
    path('subjects/', include('subjects.urls')),
    path('enrollments/', include('enrollment.urls')),
    path('grades/', include('grades.urls')),
    path('accounts/', include('accounts.urls')),
]
