from django.urls import path
from . import views

app_name = 'grades'

urlpatterns = [
    path('', views.grade_list, name='list'),
    path('add/', views.grade_create, name='add'),
    path('<int:pk>/edit/', views.grade_update, name='edit'),
    path('<int:pk>/delete/', views.grade_delete, name='delete'),
]
