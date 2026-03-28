from django.urls import path
from . import views

app_name = "alumni"

urlpatterns = [

    path('register/', views.alumni_register, name='alumni_register'),
    path('login/', views.alumni_login, name='alumni_login'),
    path('dashboard/', views.alumni_dashboard, name='alumni_dashboard'),

    path('post-job/', views.post_job, name='post_job'),
    path('my-jobs/', views.my_jobs, name='my_jobs'),
    path('edit-job/<int:id>/', views.edit_job, name='edit_job'),
    path('delete-job/<int:id>/', views.delete_job, name='delete_job'),

    path('create-guidance/',views.create_guidance_post,name='create_guidance_post'),
    path('manage-posts/',views.manage_guidance_posts,name='manage_guidance_posts'),
    path('edit-post/<int:id>/',views.edit_guidance_post,name='edit_guidance_post'),
    path('delete-post/<int:id>/',views.delete_guidance_post,name='delete_guidance_post'),
    path('logout/', views.alumni_logout, name='alumni_logout'),
]