from django.shortcuts import render
from .models import Instructor
from courses.models import Course
from students.models import Student

# Create your views here.

def instructor_list(request):
    instructors = Instructor.objects.all()
    context = {
        'instructors': instructors,
    }
    return render(request, 'instructors/instructor_list.html', context)


def instructor_detail(request, id):
    instructor = Instructor.objects.get(id=id)
    courses = instructor.courses.all()
    context = {
        'instructor': instructor,
        'courses': courses,
    }
    return render(request, 'instructors/instructor_detail.html', context)
