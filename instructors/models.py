from django.db import models
from courses.models import Course

# Create your models here.

class Instructor(models.Model):
    instructor_name = models.CharField(max_length=100)
    age = models.IntegerField()
    instructor_image = models.ImageField(upload_to='instructors/', null=True, blank=True)
    courses = models.ManyToManyField(Course, related_name='instructors')
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
        
    def __str__(self):
        return self.instructor_name
