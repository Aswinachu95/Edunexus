from django.contrib import admin
from . models import StudentProfile, Department, Course, PlacementStatus, JobApplication, Achievement

@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('name', 'department')
    list_filter = ('department',)
    search_fields = ('name',)

@admin.register(StudentProfile)
class StudentProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'register_number', 'department', 'course', 'year')
    search_fields = ('register_number', 'user__username')

admin.site.register(PlacementStatus)
admin.site.register(JobApplication)
admin.site.register(Achievement)