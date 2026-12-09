from django.contrib import admin
from .models import Student, Teacher

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ("student_id", "first_name", "last_name", "email", "course", "year_level")
    search_fields = ("student_id", "first_name", "last_name", "email", "course")


@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ("teacher_id", "name", "email", "department", "specialization")
    search_fields = ("teacher_id", "name", "email", "department")
