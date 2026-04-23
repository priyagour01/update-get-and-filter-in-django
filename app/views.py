from django.shortcuts import render, redirect
from .models import Student

# Create your views here.
# CREATE
def add_student(request):
    if request.method == "POST":
        name = request.POST.get('name')
        course = request.POST.get('course')
        age = request.POST.get('age')
        Student.objects.create(name=name, course=course, age=age)
        return redirect('/')
    return render(request, 'add.html')

# READ + GET + FILTER
def test_get_filter(request):
    # GET (id=1)
    try:
        student = Student.objects.get(id=1)
    except Student.DoesNotExist:
        student = None
    # FILTER (course = MCA)
    students = Student.objects.filter(course="MCA")
    return render(request, 'test.html', {
        'student': student,
        'students': students
    })

# UPDATE
def update_student(request, id):
    student = Student.objects.get(id=id)
    if request.method == "POST":
        student.name = request.POST.get('name')
        student.course = request.POST.get('course')
        student.age = request.POST.get('age')
        student.save()
        return redirect('/')
    return render(request, 'add.html', {'student': student})

# DELETE
def delete_student(request, id):
    student = Student.objects.get(id=id)
    student.delete()
    return redirect('/')