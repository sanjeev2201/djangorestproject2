from .views import DeptView, EmpUpdationView , EmpView
from django.urls import path
urlpatterns = [
    path('dept/', DeptView.as_view(), name='dept'),
    path('emp/', EmpView.as_view(), name='emp'),
    path('emp/<int:emp_id>/', EmpUpdationView.as_view(), name='empdetail'),
]