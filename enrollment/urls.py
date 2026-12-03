from django.urls import path
from . import views

app_name = 'enrollment'

urlpatterns = [
    path('', views.enrollment_list, name='list'),
    path('add/', views.enrollment_create, name='add'),
    path('<int:pk>/edit/', views.enrollment_update, name='edit'),
    path('<int:pk>/delete/', views.enrollment_delete, name='delete'),
]
