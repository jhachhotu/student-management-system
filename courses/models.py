from django.db import models
from students.models import Student
# Create your models here.

class Course(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True, null=True)
    credits = models.IntegerField(default=3)

    def __str__(self):
        return self.name