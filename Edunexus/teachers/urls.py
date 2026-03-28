from django.urls import path
from . import views

app_name = 'teachers'

urlpatterns = [
    path('register/', views.teacher_register, name='teacher_register'),
    path('login/', views.teacher_login, name='teacher_login'),
    path('logout/', views.teacher_logout, name='teacher_logout'),
    path('dashboard/', views.teacher_dashboard, name='teacher_dashboard'),
    path('view-applications/<int:job_id>/',views.view_applications,name='view_applications'),
    path('manage-applications/',views.manage_applications, name='manage_applications'),

    path('add-job/', views.add_job, name='add_job'),
    path('delete-job/<int:id>/', views.delete_job, name='delete_job'),

    path('approve-alumni-jobs/',views.approve_alumni_jobs, name='approve_alumni_jobs'),
    path('approve-job/<int:id>/', views.approve_job, name='approve_job'),
    path('reject-job/<int:id>/', views.reject_job, name='reject_job'),

    path('add-event/', views.add_event, name='add_event'),
    path('manage-events/', views.manage_events, name="manage_events"),
    path('edit-event/<int:id>/', views.edit_event, name='edit_event'),
    path('delete-event/<int:id>/', views.delete_event, name='delete_event'),
    path('event-registrations/', views.view_event_registrations, name='view_event_registrations'),

    path("add-announcement/", views.add_announcement, name="add_announcement"),
    path("manage-announcements/", views.manage_announcements, name="manage_announcements"),
    path("edit-announcement/<int:id>/", views.edit_announcement, name="edit_announcement"),
    path("delete-announcement/<int:id>/", views.delete_announcement, name="delete_announcement"),
    
    path('achievements/', views.view_achievements, name='view_achievements'),
    path("view-placements/",views.view_placements, name="view_placements"),
]
