from django import forms
from .models import Student, Teacher


class StyledModelForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs["class"] = "form-control"


class StudentForm(StyledModelForm):
    class Meta:
        model = Student
        fields = ["student_id", "first_name", "last_name", "email", "course", "year_level"]


class TeacherForm(StyledModelForm):
    class Meta:
        model = Teacher
        fields = ["teacher_id", "name", "email", "department", "specialization"]
