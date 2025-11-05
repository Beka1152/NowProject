from django.shortcuts import render, get_object_or_404, redirect
from .models import Student
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect

def student_list(request):
    students = Student.objects.all()
    return render(request, 'students/students.html', {'students': students})

def student_detail(request, pk):
    student = get_object_or_404(Student, pk=pk)
    return render(request, 'students/detail.html', {'student': student})

def add_student(request):
    if request.method == "POST":
        Student.objects.create(
            first_name=request.POST.get("first_name"),
            last_name=request.POST.get("last_name"),
            age=request.POST.get("age"),
            group=request.POST.get("group"),
            photo=request.FILES.get("photo"),  # сохраняем фото
        )
        return redirect("student_list")
    return render(request, "students/add_student.html")

def edit_student(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == "POST":
        student.first_name = request.POST.get("first_name")
        student.last_name = request.POST.get("last_name")
        student.age = request.POST.get("age")
        student.group = request.POST.get("group")

        # если пользователь загрузил новое фото — обновляем
        if request.FILES.get("photo"):
            student.photo = request.FILES["photo"]

        student.save()
        return redirect("student_list")
    return render(request, "students/edit_student.html", {"student": student})

def delete_student(request, pk):
    student = get_object_or_404(Student, pk=pk)
    student.delete()
    return redirect("student_list")

def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("login")
    else:
        form = UserCreationForm()
    return render(request, "students/register.html", {"form": form})

@login_required(login_url="login")
def student_list(request):
    students = Student.objects.all()
    return render(request, "students/students.html", {"students": students})