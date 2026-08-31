from django.shortcuts import render, redirect, get_object_or_404

from .models import (
    Department,
    Employee,
    Project,
    Attendance,
    Leave,
    Salary,
)


# =========================================================
# DASHBOARD
# =========================================================

def dashboard(request):

    context = {
        "department_count": Department.objects.count(),
        "employee_count": Employee.objects.count(),
        "project_count": Project.objects.count(),
        "attendance_count": Attendance.objects.count(),
        "leave_count": Leave.objects.count(),
        "salary_count": Salary.objects.count(),
    }

    return render(request, "dashboard.html", context)


# =========================================================
# DEPARTMENT
# =========================================================

def department_list(request):

    departments = Department.objects.all()

    return render(
        request,
        "department_list.html",
        {"departments": departments}
    )


def department_add(request):

    if request.method == "POST":

        name = request.POST.get("name")
        description = request.POST.get("description")

        Department.objects.create(
            name=name,
            description=description
        )

        return redirect("department_list")

    return render(request, "department_add.html")


def department_edit(request, id):

    department = get_object_or_404(
        Department,
        id=id
    )

    if request.method == "POST":

        department.name = request.POST.get("name")
        department.description = request.POST.get("description")

        department.save()

        return redirect("department_list")

    return render(
        request,
        "department_edit.html",
        {"department": department}
    )


def department_delete(request, id):

    department = get_object_or_404(
        Department,
        id=id
    )

    department.delete()

    return redirect("department_list")


# =========================================================
# EMPLOYEE
# =========================================================

def employee_list(request):

    employees = Employee.objects.select_related(
        "department"
    ).all()

    return render(
        request,
        "employee_list.html",
        {"employees": employees}
    )


def employee_add(request):

    departments = Department.objects.all()

    if request.method == "POST":

        name = request.POST.get("name")
        email = request.POST.get("email")
        phone = request.POST.get("phone")
        department_id = request.POST.get("department")
        joining_date = request.POST.get("joining_date")

        Employee.objects.create(
            name=name,
            email=email,
            phone=phone,
            department_id=department_id,
            joining_date=joining_date
        )

        return redirect("employee_list")

    return render(
        request,
        "employee_add.html",
        {"departments": departments}
    )


def employee_edit(request, id):

    employee = get_object_or_404(
        Employee,
        id=id
    )

    departments = Department.objects.all()

    if request.method == "POST":

        employee.name = request.POST.get("name")
        employee.email = request.POST.get("email")
        employee.phone = request.POST.get("phone")
        employee.department_id = request.POST.get("department")
        employee.joining_date = request.POST.get("joining_date")

        employee.save()

        return redirect("employee_list")

    return render(
        request,
        "employee_edit.html",
        {
            "employee": employee,
            "departments": departments
        }
    )


def employee_delete(request, id):

    employee = get_object_or_404(
        Employee,
        id=id
    )

    employee.delete()

    return redirect("employee_list")


def employee_detail(request, id):

    employee = get_object_or_404(
        Employee,
        id=id
    )

    return render(
        request,
        "employee_detail.html",
        {"employee": employee}
    )


# =========================================================
# PROJECT
# =========================================================

def project_list(request):

    projects = Project.objects.all()

    return render(
        request,
        "project_list.html",
        {"projects": projects}
    )


def project_add(request):

    employees = Employee.objects.all()

    if request.method == "POST":

        name = request.POST.get("name")
        description = request.POST.get("description")
        start_date = request.POST.get("start_date")
        end_date = request.POST.get("end_date")

        project = Project.objects.create(
            name=name,
            description=description,
            start_date=start_date,
            end_date=end_date
        )

        employee_ids = request.POST.getlist("employees")

        project.employees.set(employee_ids)

        return redirect("project_list")

    return render(
        request,
        "project_add.html",
        {"employees": employees}
    )


def project_edit(request, id):

    project = get_object_or_404(
        Project,
        id=id
    )

    employees = Employee.objects.all()

    if request.method == "POST":

        project.name = request.POST.get("name")
        project.description = request.POST.get("description")
        project.start_date = request.POST.get("start_date")
        project.end_date = request.POST.get("end_date")

        project.save()

        employee_ids = request.POST.getlist("employees")

        project.employees.set(employee_ids)

        return redirect("project_list")

    return render(
        request,
        "project_edit.html",
        {
            "project": project,
            "employees": employees
        }
    )


def project_delete(request, id):

    project = get_object_or_404(
        Project,
        id=id
    )

    project.delete()

    return redirect("project_list")


def project_detail(request, id):

    project = get_object_or_404(
        Project,
        id=id
    )

    return render(
        request,
        "project_detail.html",
        {"project": project}
    )


# =========================================================
# ATTENDANCE
# =========================================================

def attendance_list(request):

    attendances = Attendance.objects.select_related(
        "employee"
    ).all()

    return render(
        request,
        "attendance_list.html",
        {"attendances": attendances}
    )


def attendance_add(request):

    employees = Employee.objects.all()

    if request.method == "POST":

        employee_id = request.POST.get("employee")
        date = request.POST.get("date")
        status = request.POST.get("status")

        Attendance.objects.create(
            employee_id=employee_id,
            date=date,
            status=status
        )

        return redirect("attendance_list")

    return render(
        request,
        "attendance_add.html",
        {"employees": employees}
    )


def attendance_edit(request, id):

    attendance = get_object_or_404(
        Attendance,
        id=id
    )

    employees = Employee.objects.all()

    if request.method == "POST":

        attendance.employee_id = request.POST.get("employee")
        attendance.date = request.POST.get("date")
        attendance.status = request.POST.get("status")

        attendance.save()

        return redirect("attendance_list")

    return render(
        request,
        "attendance_edit.html",
        {
            "attendance": attendance,
            "employees": employees
        }
    )


def attendance_delete(request, id):

    attendance = get_object_or_404(
        Attendance,
        id=id
    )

    attendance.delete()

    return redirect("attendance_list")


# =========================================================
# LEAVE
# =========================================================

def leave_list(request):

    leaves = Leave.objects.select_related(
        "employee"
    ).all()

    return render(
        request,
        "leave_list.html",
        {"leaves": leaves}
    )


def leave_add(request):

    employees = Employee.objects.all()

    if request.method == "POST":

        employee_id = request.POST.get("employee")
        start_date = request.POST.get("start_date")
        end_date = request.POST.get("end_date")
        reason = request.POST.get("reason")
        status = request.POST.get("status")

        Leave.objects.create(
            employee_id=employee_id,
            start_date=start_date,
            end_date=end_date,
            reason=reason,
            status=status
        )

        return redirect("leave_list")

    return render(
        request,
        "leave_add.html",
        {"employees": employees}
    )


def leave_edit(request, id):

    leave = get_object_or_404(
        Leave,
        id=id
    )

    employees = Employee.objects.all()

    if request.method == "POST":

        leave.employee_id = request.POST.get("employee")
        leave.start_date = request.POST.get("start_date")
        leave.end_date = request.POST.get("end_date")
        leave.reason = request.POST.get("reason")
        leave.status = request.POST.get("status")

        leave.save()

        return redirect("leave_list")

    return render(
        request,
        "leave_edit.html",
        {
            "leave": leave,
            "employees": employees
        }
    )


def leave_delete(request, id):

    leave = get_object_or_404(
        Leave,
        id=id
    )

    leave.delete()

    return redirect("leave_list")


# =========================================================
# SALARY
# =========================================================

def salary_list(request):

    salaries = Salary.objects.select_related(
        "employee"
    ).all()

    return render(
        request,
        "salary_list.html",
        {"salaries": salaries}
    )


def salary_add(request):

    employees = Employee.objects.all()

    if request.method == "POST":

        employee_id = request.POST.get("employee")
        month = request.POST.get("month")
        basic_salary = request.POST.get("basic_salary")
        allowance = request.POST.get("allowance")
        deduction = request.POST.get("deduction")

        net_salary = (
            float(basic_salary)
            + float(allowance)
            - float(deduction)
        )

        Salary.objects.create(
            employee_id=employee_id,
            month=month,
            basic_salary=basic_salary,
            allowance=allowance,
            deduction=deduction,
            net_salary=net_salary
        )

        return redirect("salary_list")

    return render(
        request,
        "salary_add.html",
        {"employees": employees}
    )


def salary_edit(request, id):

    salary = get_object_or_404(
        Salary,
        id=id
    )

    employees = Employee.objects.all()

    if request.method == "POST":

        salary.employee_id = request.POST.get("employee")
        salary.month = request.POST.get("month")
        salary.basic_salary = request.POST.get("basic_salary")
        salary.allowance = request.POST.get("allowance")
        salary.deduction = request.POST.get("deduction")

        salary.net_salary = (
            float(salary.basic_salary)
            + float(salary.allowance)
            - float(salary.deduction)
        )

        salary.save()

        return redirect("salary_list")

    return render(
        request,
        "salary_edit.html",
        {
            "salary": salary,
            "employees": employees
        }
    )


def salary_delete(request, id):

    salary = get_object_or_404(
        Salary,
        id=id
    )

    salary.delete()

    return redirect("salary_list")

