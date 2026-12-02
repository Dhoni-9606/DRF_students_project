from django.urls import path
from .import views

urlpatterns = [
    path('students/',views.studentsView),#GET and POST
    path('students/<int:pk>/',views.studentsDetailView),#GET ,PUT and DELETE


    #class based urls  path 
    path ('employees/',views.Employees.as_view())
]

