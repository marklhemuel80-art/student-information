from django.urls import path
from . import views

app_name = 'subjects'

urlpatterns = [
    path('', views.subject_list, name='list'),
    path('add/', views.subject_create, name='add'),
    path('<int:pk>/edit/', views.subject_update, name='edit'),
    path('<int:pk>/delete/', views.subject_delete, name='delete'),
]
