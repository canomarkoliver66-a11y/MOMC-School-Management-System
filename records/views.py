from django.contrib import messages
from django.contrib.auth import login, logout, get_user_model
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.db import transaction
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from .forms import (
    StudentForm,
    TeacherForm,
    StudentRegistrationForm,
    TeacherRegistrationForm,
)
from .models import Student, Teacher

User = get_user_model()


def student_register(request):
    form = StudentRegistrationForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        with transaction.atomic():
            user = User.objects.create_user(
                username=form.cleaned_data["username"],
                password=form.cleaned_data["password"],
            )

            student = form.save(commit=False)
            student.user = user
            student.save()

        messages.success(request, "Student registration successful.")
        return redirect("login")

    return render(request, "registration/register.html", {
        "form": form,
        "role": "Student",
    })


def teacher_register(request):
    form = TeacherRegistrationForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        with transaction.atomic():
            user = User.objects.create_user(
                username=form.cleaned_data["username"],
                password=form.cleaned_data["password"],
            )

            teacher = form.save(commit=False)
            teacher.user = user
            teacher.save()

        messages.success(request, "Teacher registration successful.")
        return redirect("login")

    return render(request, "registration/register.html", {
        "form": form,
        "role": "Teacher",
    })


def user_login(request):
    if request.user.is_authenticated:
        return redirect("dashboard")

    form = AuthenticationForm(request, data=request.POST or None)

    if request.method == "POST" and form.is_valid():
        user = form.get_user()
        login(request, user)
        return redirect("dashboard")

    return render(request, "registration/login.html", {
        "form": form,
    })


@login_required
def user_logout(request):
    if request.method == "POST":
        logout(request)
        return redirect("login")

    return redirect("dashboard")


def role_required(role):
    def decorator(view_func):
        from django.contrib.auth.decorators import user_passes_test

        def check(user):
            if user.is_superuser or user.is_staff:
                return True

            if role == "student":
                return Student.objects.filter(user=user).exists()

            if role == "teacher":
                return Teacher.objects.filter(user=user).exists()

            return False

        return user_passes_test(check, login_url="login")(view_func)

    return decorator


@login_required
def dashboard(request):
    if request.user.is_superuser or request.user.is_staff:
        return render(request, "records/dashboard.html", {
            "student_count": Student.objects.count(),
            "teacher_count": Teacher.objects.count(),
            "recent_students": Student.objects.all()[:5],
            "recent_teachers": Teacher.objects.all()[:5],
        })

    if Student.objects.filter(user=request.user).exists():
        return render(request, "records/dashboard.html", {
            "student_count": Student.objects.filter(user=request.user).count(),
            "teacher_count": 0,
            "recent_students": Student.objects.filter(user=request.user),
            "recent_teachers": [],
        })

    if Teacher.objects.filter(user=request.user).exists():
        return render(request, "records/dashboard.html", {
            "student_count": 0,
            "teacher_count": Teacher.objects.filter(user=request.user).count(),
            "recent_students": [],
            "recent_teachers": Teacher.objects.filter(user=request.user),
        })

    logout(request)
    return redirect("login")


@role_required("admin")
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

    return render(request, "records/student_list.html", {
        "students": students,
        "query": query,
    })


@role_required("admin")
def student_create(request):
    form = StudentForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Student record added successfully.")
        return redirect("students:list")

    return render(request, "records/form.html", {
        "form": form,
        "page_title": "Add Student",
        "cancel_url": "students:list",
    })


@role_required("admin")
def student_update(request, pk):
    student = get_object_or_404(Student, pk=pk)
    form = StudentForm(request.POST or None, instance=student)

    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Student record updated successfully.")
        return redirect("students:list")

    return render(request, "records/form.html", {
        "form": form,
        "page_title": "Edit Student",
        "cancel_url": "students:list",
    })


@role_required("admin")
def student_delete(request, pk):
    student = get_object_or_404(Student, pk=pk)

    if request.method == "POST":
        student.delete()
        messages.success(request, "Student record deleted.")
        return redirect("students:list")

    return render(request, "records/confirm_delete.html", {
        "object": student,
        "kind": "student",
        "cancel_url": "students:list",
    })


@role_required("admin")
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

    return render(request, "records/teacher_list.html", {
        "teachers": teachers,
        "query": query,
    })


@role_required("admin")
def teacher_create(request):
    form = TeacherForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Teacher record added successfully.")
        return redirect("teachers:list")

    return render(request, "records/form.html", {
        "form": form,
        "page_title": "Add Teacher",
        "cancel_url": "teachers:list",
    })


@role_required("admin")
def teacher_update(request, pk):
    teacher = get_object_or_404(Teacher, pk=pk)
    form = TeacherForm(request.POST or None, instance=teacher)

    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Teacher record updated successfully.")
        return redirect("teachers:list")

    return render(request, "records/form.html", {
        "form": form,
        "page_title": "Edit Teacher",
        "cancel_url": "teachers:list",
    })


@role_required("admin")
def teacher_delete(request, pk):
    teacher = get_object_or_404(Teacher, pk=pk)

    if request.method == "POST":
        teacher.delete()
        messages.success(request, "Teacher record deleted.")
        return redirect("teachers:list")

    return render(request, "records/confirm_delete.html", {
        "object": teacher,
        "kind": "teacher",
        "cancel_url": "teachers:list",
    })