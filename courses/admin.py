from django.contrib import admin
from .models import Course

# Register your models here.

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('course_name', 'course_code', 'number_hours_session', 'created_at')
    search_fields = ('course_name', 'course_code')
    list_filter = ('created_at',)
