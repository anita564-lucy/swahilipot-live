from django.contrib import admin
from .models import Show

@admin.register(Show)
class ShowAdmin(admin.ModelAdmin):
    list_display  = ['name', 'host', 'schedule', 'frequency', 'is_active', 'order']
    list_editable = ['is_active', 'order']
    list_filter   = ['is_active', 'frequency']
    search_fields = ['name', 'host']
