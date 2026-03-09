from django.db import models
from courses.models import Course

# Create your models here.

class Student(models.Model):
    students_name = models.CharField(max_length=100)
    student_age = models.IntegerField()
    student_photo = models.ImageField(upload_to='students/', null=True, blank=True)
    courses = models.ManyToManyField(Course, related_name='students')
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
        
    def __str__(self):
        return self.students_name
