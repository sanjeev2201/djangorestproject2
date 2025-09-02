from rest_framework import serializers
from .models import Department , Employee
class DeptSerializer(serializers.ModelSerializer):
    class Meta:
        model = Department
        fields ="__all__"
class EmpSerializer(serializers.ModelSerializer):
    department = DeptSerializer(source ='dept' , read_only=True)
    class Meta:
        model = Employee
        fields = "__all__"         # ['emp_id' , 'emp_name' , 'emp_email' , 'emp_phone' , 'created_date' , 'updated_date' , 'status' , 'dept']