from rest_framework import serializers
from rest_framework import serializers
from .models import Student        # Only Student comes from students.models
from courses.models import Course  # Import Course from courses app
from grades.models import Grade    # Import Grade from grades app


class StudentSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source='user.username', read_only=True)
    email = serializers.CharField(source='user.email', read_only=True)

    class Meta:
        model = Student
        fields = ['id', 'username', 'email', 'age', 'courses']