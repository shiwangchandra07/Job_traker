from django.contrib import admin

from .models import Application


@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = ('company_name', 'role_title', 'application_type', 'status', 'application_date', 'user')
    list_filter = ('status', 'application_type')
    search_fields = ('company_name', 'role_title', 'user__username')
