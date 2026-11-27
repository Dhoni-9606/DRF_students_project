from django.urls import path
from .import views

urlpatterns = [
    path('students/',views.studentsView),#GET and POST
    path('students/<int:pk>/',views.studentsDetailView),#GET ,PUT and DELETE
]

