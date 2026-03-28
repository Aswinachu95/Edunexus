from django.contrib import admin
from .models import TeacherProfile,JobOpening,Event,Announcement


@admin.register(TeacherProfile)
class TeacherProfileAdmin(admin.ModelAdmin):
    list_display = (
        'user',
        'teacher_number',
        'department',
        'is_placement_officer'
    )

    list_filter = ('department', 'is_placement_officer')
    search_fields = ('user__username', 'teacher_number')

    actions = ['make_placement_officer', 'remove_placement_officer']

    def make_placement_officer(self, request, queryset):
        queryset.update(is_placement_officer=True)
    make_placement_officer.short_description = "Mark selected teachers as Placement Officers"

    def remove_placement_officer(self, request, queryset):
        queryset.update(is_placement_officer=False)
    remove_placement_officer.short_description = "Remove Placement Officer role"

admin.site.register(JobOpening)
admin.site.register(Event)
admin.site.register(Announcement)
