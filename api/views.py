from django.shortcuts import render
from django.http import JsonResponse

# Create your views here.
def studentsView(request):
    students={'name':'dhoni'}
    return JsonResponse(students)
