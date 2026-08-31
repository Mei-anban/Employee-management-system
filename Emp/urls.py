from django.urls import path
from . import views


urlpatterns = [

    # =========================
    # DASHBOARD
    # =========================

    path(
        "",
        views.dashboard,
        name="dashboard"
    ),


    # =========================
    # DEPARTMENT
    # =========================

    path(
        "departments/",
        views.department_list,
        name="department_list"
    ),

    path(
        "departments/add/",
        views.department_add,
        name="department_add"
    ),

    path(
        "departments/edit/<int:id>/",
        views.department_edit,
        name="department_edit"
    ),

    path(
        "departments/delete/<int:id>/",
        views.department_delete,
        name="department_delete"
    ),


    # =========================
    # EMPLOYEE
    # =========================

    path(
        "employees/",
        views.employee_list,
        name="employee_list"
    ),

    path(
        "employees/add/",
        views.employee_add,
        name="employee_add"
    ),

    path(
        "employees/edit/<int:id>/",
        views.employee_edit,
        name="employee_edit"
    ),

    path(
        "employees/delete/<int:id>/",
        views.employee_delete,
        name="employee_delete"
    ),

    path(
        "employees/<int:id>/",
        views.employee_detail,
        name="employee_detail"
    ),


    # =========================
    # PROJECT
    # =========================

    path(
        "projects/",
        views.project_list,
        name="project_list"
    ),

    path(
        "projects/add/",
        views.project_add,
        name="project_add"
    ),

    path(
        "projects/edit/<int:id>/",
        views.project_edit,
        name="project_edit"
    ),

    path(
        "projects/delete/<int:id>/",
        views.project_delete,
        name="project_delete"
    ),

    path(
        "projects/<int:id>/",
        views.project_detail,
        name="project_detail"
    ),


    # =========================
    # ATTENDANCE
    # =========================

    path(
        "attendance/",
        views.attendance_list,
        name="attendance_list"
    ),

    path(
        "attendance/add/",
        views.attendance_add,
        name="attendance_add"
    ),

    path(
        "attendance/edit/<int:id>/",
        views.attendance_edit,
        name="attendance_edit"
    ),

    path(
        "attendance/delete/<int:id>/",
        views.attendance_delete,
        name="attendance_delete"
    ),


    # =========================
    # LEAVE
    # =========================

    path(
        "leave/",
        views.leave_list,
        name="leave_list"
    ),

    path(
        "leave/add/",
        views.leave_add,
        name="leave_add"
    ),

    path(
        "leave/edit/<int:id>/",
        views.leave_edit,
        name="leave_edit"
    ),

    path(
        "leave/delete/<int:id>/",
        views.leave_delete,
        name="leave_delete"
    ),


    # =========================
    # SALARY
    # =========================

    path(
        "salary/",
        views.salary_list,
        name="salary_list"
    ),

    path(
        "salary/add/",
        views.salary_add,
        name="salary_add"
    ),

    path(
        "salary/edit/<int:id>/",
        views.salary_edit,
        name="salary_edit"
    ),

    path(
        "salary/delete/<int:id>/",
        views.salary_delete,
        name="salary_delete"
    ),

]