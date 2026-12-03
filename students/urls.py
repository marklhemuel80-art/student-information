from django.urls import path
from . import views

app_name = 'students'

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('list/', views.student_list, name='list'),
    path('add/', views.student_create, name='add'),
    path('<int:pk>/edit/', views.student_update, name='edit'),
    path('<int:pk>/delete/', views.student_delete, name='delete'),
]
