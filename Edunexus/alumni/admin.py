from django.contrib import admin
from .models import AlumniProfile, CareerGuidance, AlumniJobPost


class AlumniProfileAdmin(admin.ModelAdmin):

    list_display = (
        "full_name",
        "email",
        "phone_number",
        "linkedin_profile",
        "created_at"
    )

    search_fields = (
        "full_name",
        "email",
        "phone_number"
    )

    list_filter = ("created_at",)


admin.site.register(AlumniProfile, AlumniProfileAdmin)
admin.site.register(CareerGuidance)
admin.site.register(AlumniJobPost)
