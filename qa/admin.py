from django.contrib import admin
from .models import Question, CallerLog

class CallerLogInline(admin.TabularInline):
    model  = CallerLog
    extra  = 0
    fields = ['name', 'via', 'logged_at']
    readonly_fields = ['logged_at']

@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display  = ['show', 'text', 'correct', 'created_at', 'is_active']
    list_filter   = ['show', 'is_active']
    inlines       = [CallerLogInline]

@admin.register(CallerLog)
class CallerLogAdmin(admin.ModelAdmin):
    list_display = ['name', 'via', 'question', 'logged_at']
    list_filter  = ['via', 'question__show']
