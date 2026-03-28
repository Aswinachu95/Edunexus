from django.urls import path
from . import views

app_name = 'students'


urlpatterns = [
    path('register/', views.student_register, name='student_register'),
    path('login/', views.student_login, name='student_login'),
    path('dashboard/', views.student_dashboard, name='student_dashboard'),
    path('jobs/', views.job_list, name='job_list'),

    path('apply-job/<int:job_id>/', views.apply_teacher_job, name='apply_teacher_job'),
    path('apply-alumni-job/<int:job_id>/', views.apply_alumni_job, name='apply_alumni_job'),


    path('my-applications/', views.my_applications, name='my_applications'),
    path("update-application/<int:app_id>/", views.update_application_status, name="update_application_status"),

    
    path('add-achievement/', views.add_achievement, name='add_achievement'),
    path('my-achievements/', views.my_achievements, name='my_achievements'),
    path('edit-achievement/<int:id>/', views.edit_achievement, name='edit_achievement'),
    path('delete-achievement/<int:id>/', views.delete_achievement, name='delete_achievement'),

    path("announcements/", views.view_announcements, name="view_announcements"),
    path('events/', views.view_events, name='view_events'),
    path('apply-event/<int:event_id>/', views.apply_event, name='apply_event'),
    path('career-guidance/',views.career_guidance,name='career_guidance'),
    path('logout/', views.student_logout, name='student_logout'),
]
