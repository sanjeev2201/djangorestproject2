from django.db import models

# Create your models here.
class Department(models.Model):
    dept_id = models.BigAutoField(primary_key=True)
    dept_name = models.CharField(max_length=10)
    dept_code = models.CharField(max_length=10 , unique=True)
    created_date = models.DateTimeField()
    updated_date = models.DateTimeField(null=True)
    status = models.BooleanField(default=True)
    class Meta:
        db_table = 'Department'
class Employee(models.Model):
    emp_id = models.BigAutoField(primary_key=True)
    emp_name = models.CharField(max_length=10)
    emp_email = models.EmailField(max_length=100 , unique=True)
    emp_phone = models.CharField(max_length=15)
    created_date = models.DateTimeField()
    updated_date = models.DateTimeField(null=True)
    status = models.BooleanField(default=True)
    dept = models.ForeignKey(Department , on_delete=models.CASCADE , related_name='employees' , null=True)
    class Meta:
        db_table = 'Employee'