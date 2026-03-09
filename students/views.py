from django.shortcuts import render
from .models import Student

# Create your views here.

def student_list(request):
    students = Student.objects.all()
    context = {
        'students': students,
    }
    return render(request, 'students/student_list.html', context)


def student_detail(request, id):
    student = Student.objects.get(id=id)
    courses = student.courses.all()
    context = {
        'student': student,
        'courses': courses,
    }
    return render(request, 'students/student_detail.html', context)
