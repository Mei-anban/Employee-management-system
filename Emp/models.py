from django.db import models


class Department(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Employee(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    department = models.ForeignKey(
        Department,
        on_delete=models.CASCADE
    )
    joining_date = models.DateField()

    def __str__(self):
        return self.name


class Project(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    start_date = models.DateField()
    end_date = models.DateField(null=True, blank=True)

    employees = models.ManyToManyField(
        Employee,
        blank=True
    )

    def __str__(self):
        return self.name


class Attendance(models.Model):
    employee = models.ForeignKey(
        Employee,
        on_delete=models.CASCADE
    )
    date = models.DateField()
    status = models.CharField(max_length=20)

    def __str__(self):
        return f"{self.employee.name} - {self.date}"


class Leave(models.Model):
    employee = models.ForeignKey(
        Employee,
        on_delete=models.CASCADE
    )
    start_date = models.DateField()
    end_date = models.DateField()
    reason = models.TextField()
    status = models.CharField(
        max_length=20,
        default="Pending"
    )

    def __str__(self):
        return f"{self.employee.name} - {self.status}"


class Salary(models.Model):
    employee = models.ForeignKey(
        Employee,
        on_delete=models.CASCADE
    )
    month = models.CharField(max_length=20)
    basic_salary = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )
    allowance = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )
    deduction = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )
    net_salary = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    def __str__(self):
        return f"{self.employee.name} - {self.month}"

