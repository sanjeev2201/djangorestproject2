from django.shortcuts import render
from .models import Department , Employee
from .serializer import DeptSerializer , EmpSerializer
from rest_framework.views import APIView
from rest_framework.response import Response
from datetime import datetime
# Create your views here.
class DeptView(APIView):
    def get(self , request):
        department = Department.objects.filter(status=True).all()
        serializer = DeptSerializer(department , many=True)
        return Response(serializer.data)
    
    def post(self , request):
        try:
            payload = request.data
            payload['created_date'] = datetime.now()
            serializer = DeptSerializer(data =payload )
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data , status=201)
            return Response(serializer.errors , status=400)
        except Exception as e:
            return Response({"error": str(e)} , status=500)
class EmpView(APIView):
    def get(self , request):
        employee = Employee.objects.all()
        serializer = EmpSerializer(employee , many=True)
        return Response(serializer.data)

    def post(self , request):
        try:
            payload = request.data
            payload['created_date'] = datetime.now()
            serializer = EmpSerializer(data =payload )
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data , status=201)
            return Response(serializer.errors , status=400)
        except Exception as e:
            return Response({"error": str(e)} , status=500)
        
class EmpUpdationView(APIView):
    def get(self,request , emp_id):
        try:
            emp_details = Employee.objects.get(emp_id = emp_id , status = True)
            serializer = EmpSerializer(emp_details)
            return Response(serializer.data)
        except Employee.DoesNotExist:
            return Response({'error':"Employee not found"},status=404)
        
    def put(self, request , emp_id):
        try:
            emp_details = Employee.objects.get(emp_id = emp_id , status = True)
            payload  = request.data
            payload['updated_date'] = datetime.now()
            serializer = EmpSerializer(emp_details , data =payload , partial = True)
            if serializer.is_valid():
                serializer.save()
                return Response({'success':"Employee updated successfully"}, status=200)

            else:
                return Response(serializer.errors , status=400)
        except Employee.DoesNotExist:
            return Response({'error':"employee not found"} , status=404)

    def delete(self, request, emp_id):
        try:
            emp_details = Employee.objects.get(emp_id=emp_id, status=True)
            emp_details.status = False
            emp_details.updated_date = datetime.now()
            emp_details.save()
            return Response({'success': "Employee deleted successfully"}, status=200)
        except Employee.DoesNotExist:
            return Response({'error': "employee not found"}, status=404)
