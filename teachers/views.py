from django.shortcuts import render, redirect
from .models import Teacher

# Create your views here.

def teachers_list(request):
    teachers = Teacher.objects.all()
    return render(request, "teachers/index.html", {"allteachers":teachers})

def add_teachers(request):
    if request.method == "POST":
        name = request.POST.get('name')
        subject = request.POST.get('subject')
        contact = request.POST.get('contact')
        email = request.POST.get('email')
        image = request.FILES.get('image')

        teachers = Teacher(
            name = name,
            subject = subject,
            contact = contact,
            email = email,
            image = image if image else None
        )
        teachers.save()
        return redirect("all-teachers")
    return render(request, "teachers/index.html")

def update_teachers(request, id):
    if request.method == "POST":
        name = request.POST.get('name')
        subject = request.POST.get('subject')
        contact = request.POST.get('contact')
        email = request.POST.get('email')
        image = request.FILES.get('image')

        teachers = Teacher(
            id = id,
            name = name,
            subject = subject,
            contact = contact,
            email = email,
            image = image if image else None
        )
        teachers.save()
        return redirect("all-teachers")
    return render(request, 'teachers/index.html',{'teachers': teachers} )

def delete_teachers(request, id):
    teachers = Teacher.objects.filter(id=id)
    teachers.delete()

    return redirect("all-teachers")