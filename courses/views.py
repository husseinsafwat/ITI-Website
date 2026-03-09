from django.shortcuts import render
from .models import Course
from students.models import Student

# Create your views here.

def course_list(request):
    courses = Course.objects.all()
    context = {
        'courses': courses,
    }
    return render(request, 'courses/course_list.html', context)


def course_detail(request, id):
    course = Course.objects.get(id=id)
    students = course.students.all()
    context = {
        'course': course,
        'students': students,
    }
    return render(request, 'courses/course_detail.html', context)
