from django.contrib import admin
from .models import (
    Department,
    Employee,
    Project,
    Attendance,
    Leave,
    Salary
)


@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ("id", "name")
    search_fields = ("name",)


@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "name",
        "email",
        "phone",
        "department",
        "joining_date",
    )
    search_fields = ("name", "email")
    list_filter = ("department",)


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "name",
        "start_date",
        "end_date",
    )
    search_fields = ("name",)
    filter_horizontal = ("employees",)


@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "employee",
        "date",
        "status",
    )
    search_fields = ("employee__name",)
    list_filter = ("status", "date")


@admin.register(Leave)
class LeaveAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "employee",
        "start_date",
        "end_date",
        "status",
    )
    search_fields = ("employee__name",)
    list_filter = ("status",)


@admin.register(Salary)
class SalaryAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "employee",
        "month",
        "basic_salary",
        "allowance",
        "deduction",
        "net_salary",
    )
    search_fields = ("employee__name",)
    list_filter = ("month",)