from django.urls import path
from . import views

app_name = 'teachers'

urlpatterns = [
    path('', views.teacher_list, name='list'),
    path('add/', views.teacher_create, name='add'),
    path('<int:pk>/edit/', views.teacher_update, name='edit'),
    path('<int:pk>/delete/', views.teacher_delete, name='delete'),
]
