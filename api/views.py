from django.shortcuts import render
from django.http import JsonResponse, HttpResponse
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Student
from .serializers import StudentSerializer
from django.shortcuts import redirect, render


def student_list_page(request):
    students = Student.objects.all()
    return render(request, 'students/list.html', {'students': students})

def student_create_page(request):
    if request.method == 'POST':
        Student.objects.create(
            name=request.POST['name'],
            age=request.POST['age'],
            email=request.POST['email']
        )
        return redirect('student_list_page')

    return render(request, 'students/create.html')
def student_update_page(request, pk):
    student = Student.objects.get(pk=pk)

    if request.method == 'POST':
        student.name = request.POST['name']
        student.age = request.POST['age']
        student.email = request.POST['email']
        student.save()
        return redirect('student_list_page')

    return render(request, 'students/update.html', {'student': student})
def student_delete_page(request, pk):
    Student.objects.get(pk=pk).delete()
    return redirect('student_list_page')


@api_view(['GET', 'POST'])
def student_list_create(request):
    if request.method == 'GET':
        students = Student.objects.all()
        serializer = StudentSerializer(students, many=True)
        return Response(serializer.data)

    if request.method == 'POST':
        serializer = StudentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)

@api_view(['GET', 'PUT', 'DELETE'])
def student_detail(request, pk):
    try:
        student = Student.objects.get(pk=pk)
    except Student.DoesNotExist:
        return Response(status=404)

    if request.method == 'GET':
        serializer = StudentSerializer(student)
        return Response(serializer.data)

    if request.method == 'PUT':
        serializer = StudentSerializer(student, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=400)

    if request.method == 'DELETE':
        student.delete()
        return Response(status=204)








# def hello(request):
#     return JsonResponse({
#         'message' : 'Hello from Django REST Frameowrk'
#     })
    
# @api_view(['POST'])
# def create_student(request):
#     serializer = StudentSerializer(data = request.data)
#     if serializer.is_valid():
#         serializer.save()
#         return Response(serializer.data)
#     return Response(serializer.errors)

# @api_view(['GET'])
# def get_all_students(request):
#     student = Student.objects.all()
#     serializer = StudentSerializer(student, many = True)
#     return Response(serializer.data)

# @api_view(['GET'])
# def get_single(request, id):
#     student = Student.objects.get(id = id)
#     serializer = StudentSerializer(student)
#     return Response(serializer.data)

# @api_view(['PUT'])
# def update_student(request, id):
#     student = Student.objects.get(id = id)
#     serializer = StudentSerializer(student, data = request.data, partial=True)
#     if serializer.is_valid():
#         serializer.save()
#         return Response(serializer.data)
#     return Response(serializer.errors)

# @api_view(['DELETE'])
# def delete_student(request, id):
#     student = Student.objects.get(id = id)
#     student.delete()
#     return Response({'message': 'Student deleted successfully'})


def greeting(request):
    return HttpResponse("Welcome to Django")