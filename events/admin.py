from django.contrib import admin

from .models import Registration


@admin.register(Registration)
class RegistrationAdmin(admin.ModelAdmin):
    list_display = ("full_name", "email", "phone", "organization", "created_at")
    list_filter = ("created_at",)
    search_fields = ("full_name", "email", "organization")
    readonly_fields = ("created_at",)
