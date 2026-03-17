from django.urls import path
from .views import (
    RoleListAPIView,
    StatusListAPIView,
    CollegeListAPIView,
    DepartmentListAPIView,
    CourseListAPIView,
    StudentListAPIView,
    EmployeeListAPIView,
)

urlpatterns = [
    path('roles/', RoleListAPIView.as_view(), name='role-list'),
    path('status/', StatusListAPIView.as_view(), name='status-list'),
    path('colleges/', CollegeListAPIView.as_view(), name='college-list'),
    path('departments/', DepartmentListAPIView.as_view(), name='department-list'),
    path('courses/', CourseListAPIView.as_view(), name='course-list'),
    path('students/', StudentListAPIView.as_view(), name='student-list'),
    path('employees/', EmployeeListAPIView.as_view(), name='employee-list'),
]

