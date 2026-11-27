
from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),

    path('students/', views.student_list, name='student_list'),

    path('add-student/', views.add_student, name='add_student'),

    path('students/<int:pk>/', views.student_detail, name='student_detail'),

    path('edit-student/<int:pk>/', views.edit_student, name='edit_student'),

    path('delete/<int:pk>/', views.delete_student, name='delete_student'),

    path('toggle-status/<int:pk>/', views.toggle_student_status, name='toggle_student_status'),

    path('student-id-card/<int:pk>/', views.student_id_card, name='student_id_card'),

    path('attendance/', views.mark_attendance, name='mark_attendance'),

    path('export-students/', views.export_students, name='export_students'),
]
