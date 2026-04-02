from django.contrib import admin
from .models import Issue

@admin.register(Issue)
class IssueAdmin(admin.ModelAdmin):
    list_display = ('issue_type', 'status', 'created_at')
    list_filter = ('status',)
    search_fields = ('issue_type', 'description')
    list_editable = ('status',)
