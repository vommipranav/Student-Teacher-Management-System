from django.shortcuts import render, redirect
from .models import Student

# Create your views here.

def students_list(request):
    students = Student.objects.all()
    return render(request, "index.html", {"allstudents":students})

def add_students(request):
    if request.method == "POST":
        name = request.POST.get('name')
        subject = request.POST.get('subject')
        contact = request.POST.get('contact')
        email = request.POST.get('email')
        image = request.FILES.get('image')

        students = Student(
            name = name,
            subject = subject,
            contact = contact,
            email = email,
            image = image if image else None
        )
        students.save()
        return redirect("all-students")
    return render(request, "index.html")

def update_students(request, id):
    if request.method == "POST":
        name = request.POST.get('name')
        subject = request.POST.get('subject')
        contact = request.POST.get('contact')
        email = request.POST.get('email')
        image = request.FILES.get('image')

        students = Student(
            id = id,
            name = name,
            subject = subject,
            contact = contact,
            email = email,
            image = image if image else None
        )
        students.save()
        return redirect("all-students")
    return render(request, 'index.html',{'students': students} )

def delete_students(request, id):
    students = Student.objects.filter(id=id)
    students.delete()

    return redirect("all-students")
