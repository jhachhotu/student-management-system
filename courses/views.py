from django.shortcuts import render

# Create your views here.
# courses/views.py
from rest_framework import generics
from .models import Course
from .serializers import CourseSerializer

# List all courses or create a new course
class CourseListView(generics.ListCreateAPIView):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer


# Retrieve, update, or delete a single course by ID
class CourseDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer
