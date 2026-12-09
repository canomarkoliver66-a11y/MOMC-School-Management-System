from django.contrib import admin
from django.urls import include, path
from records import views

urlpatterns = [
    path("admin/", admin.site.urls),

    path("accounts/login/", views.user_login, name="login"),
    path("accounts/logout/", views.user_logout, name="logout"),

    path(
        "accounts/register/student/",
        views.student_register,
        name="student_register"
    ),

    path(
        "accounts/register/teacher/",
        views.teacher_register,
        name="teacher_register"
    ),

    path("", views.dashboard, name="dashboard"),

    path("students/", include("records.student_urls")),
    path("teachers/", include("records.teacher_urls")),
]