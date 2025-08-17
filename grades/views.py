from django.shortcuts import render

# Create your views here.
# grades/views.py
from rest_framework import generics
from .models import Grade
from .serializers import GradeSerializer

# List all grades or create a new grade
class GradeListView(generics.ListCreateAPIView):
    queryset = Grade.objects.all()
    serializer_class = GradeSerializer


# Retrieve, update, or delete a single grade by ID
class GradeDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Grade.objects.all()
    serializer_class = GradeSerializer
