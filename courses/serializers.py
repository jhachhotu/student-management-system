from rest_framework import serializers
from .models import Course
from students.models import Student  
from grades.models import Grade 
class CourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = '__all__'


class GradeSerializer(serializers.ModelSerializer):
    student = serializers.StringRelatedField()
    course = serializers.StringRelatedField()

    class Meta:
        model = Grade
        fields = '__all__'
