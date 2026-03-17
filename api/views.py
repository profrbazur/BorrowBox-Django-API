from rest_framework import generics
from .models import (
    Role,
    Status,
    College,
    Department,
    Course,
    Student,
    Employee,
)
from .serializers import (
    RoleSerializer,
    StatusSerializer,
    CollegeSerializer,
    DepartmentSerializer,
    CourseSerializer,
    StudentSerializer,
    EmployeeSerializer,
)


class RoleListAPIView(generics.ListAPIView):
    queryset = Role.objects.all().order_by('id')
    serializer_class = RoleSerializer


class StatusListAPIView(generics.ListAPIView):
    queryset = Status.objects.all().order_by('id')
    serializer_class = StatusSerializer


class CollegeListAPIView(generics.ListAPIView):
    queryset = College.objects.all().order_by('college_name')
    serializer_class = CollegeSerializer


class DepartmentListAPIView(generics.ListAPIView):
    queryset = Department.objects.select_related('college').all().order_by('department_name')
    serializer_class = DepartmentSerializer


class CourseListAPIView(generics.ListAPIView):
    queryset = Course.objects.select_related('department', 'department__college').all().order_by('course_name')
    serializer_class = CourseSerializer


class StudentListAPIView(generics.ListAPIView):
    queryset = Student.objects.select_related(
        'course',
        'course__department',
        'course__department__college',
        'role',
        'status',
    ).all().order_by('last_name', 'first_name')
    serializer_class = StudentSerializer


class EmployeeListAPIView(generics.ListAPIView):
    queryset = Employee.objects.select_related(
        'department',
        'role',
        'status',
    ).all().order_by('last_name', 'first_name')
    serializer_class = EmployeeSerializer

