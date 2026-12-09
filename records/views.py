from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from .forms import StudentForm, TeacherForm
from .models import Student, Teacher


@login_required
def dashboard(request):
    return render(request, "records/dashboard.html", {
        "student_count": Student.objects.count(),
        "teacher_count": Teacher.objects.count(),
        "recent_students": Student.objects.all()[:5],
        "recent_teachers": Teacher.objects.all()[:5],
    })


@login_required
def student_list(request):
    query = request.GET.get("q", "").strip()
    students = Student.objects.all()
    if query:
        students = students.filter(
            Q(student_id__icontains=query) |
            Q(first_name__icontains=query) |
            Q(last_name__icontains=query) |
            Q(email__icontains=query) |
            Q(course__icontains=query)
        )
    return render(request, "records/student_list.html", {"students": students, "query": query})


@login_required
def student_create(request):
    form = StudentForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Student record added successfully.")
        return redirect("students:list")
    return render(request, "records/form.html", {"form": form, "page_title": "Add Student", "cancel_url": "students:list"})


@login_required
def student_update(request, pk):
    student = get_object_or_404(Student, pk=pk)
    form = StudentForm(request.POST or None, instance=student)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Student record updated successfully.")
        return redirect("students:list")
    return render(request, "records/form.html", {"form": form, "page_title": "Edit Student", "cancel_url": "students:list"})


@login_required
def student_delete(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == "POST":
        student.delete()
        messages.success(request, "Student record deleted.")
        return redirect("students:list")
    return render(request, "records/confirm_delete.html", {"object": student, "kind": "student", "cancel_url": "students:list"})


@login_required
def teacher_list(request):
    query = request.GET.get("q", "").strip()
    teachers = Teacher.objects.all()
    if query:
        teachers = teachers.filter(
            Q(teacher_id__icontains=query) |
            Q(name__icontains=query) |
            Q(email__icontains=query) |
            Q(department__icontains=query) |
            Q(specialization__icontains=query)
        )
    return render(request, "records/teacher_list.html", {"teachers": teachers, "query": query})


@login_required
def teacher_create(request):
    form = TeacherForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Teacher record added successfully.")
        return redirect("teachers:list")
    return render(request, "records/form.html", {"form": form, "page_title": "Add Teacher", "cancel_url": "teachers:list"})


@login_required
def teacher_update(request, pk):
    teacher = get_object_or_404(Teacher, pk=pk)
    form = TeacherForm(request.POST or None, instance=teacher)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Teacher record updated successfully.")
        return redirect("teachers:list")
    return render(request, "records/form.html", {"form": form, "page_title": "Edit Teacher", "cancel_url": "teachers:list"})


@login_required
def teacher_delete(request, pk):
    teacher = get_object_or_404(Teacher, pk=pk)
    if request.method == "POST":
        teacher.delete()
        messages.success(request, "Teacher record deleted.")
        return redirect("teachers:list")
    return render(request, "records/confirm_delete.html", {"object": teacher, "kind": "teacher", "cancel_url": "teachers:list"})
