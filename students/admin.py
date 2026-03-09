from django.contrib import admin
from .models import Student

# Register your models here.

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('students_name', 'student_age', 'created_at')
    search_fields = ('students_name',)
    filter_horizontal = ('courses',)
    list_filter = ('created_at', 'courses')
