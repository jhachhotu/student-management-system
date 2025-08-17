from django.contrib.auth.models import User
from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    age = models.IntegerField(null=True, blank=True)  # allow empty values for existing rows
    courses = models.CharField(max_length=200, null=True, blank=True)  # same for courses
