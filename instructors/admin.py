from django.contrib import admin
from .models import Instructor

# Register your models here.

@admin.register(Instructor)
class InstructorAdmin(admin.ModelAdmin):
    list_display = ('instructor_name', 'age', 'created_at')
    search_fields = ('instructor_name',)
    filter_horizontal = ('courses',)
    list_filter = ('created_at', 'courses')
