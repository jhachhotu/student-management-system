from rest_framework import serializers
from grades.models import Grade   # Import Grade model
from students.models import Student
from courses.models import Course
from students.serializers import StudentSerializer  # ✅ Import serializer instead of re-defining
from courses.serializers import CourseSerializer    # ✅ Same here

class GradeSerializer(serializers.ModelSerializer):
    # Show full student & course details (read-only)
    student = StudentSerializer(read_only=True)
    course = CourseSerializer(read_only=True)

    # Allow passing student_id & course_id when creating/updating
    student_id = serializers.PrimaryKeyRelatedField(
        queryset=Student.objects.all(), source="student", write_only=True
    )
    course_id = serializers.PrimaryKeyRelatedField(
        queryset=Course.objects.all(), source="course", write_only=True
    )

    class Meta:
        model = Grade
        fields = ["id", "student", "student_id", "course", "course_id", "grade", "remarks"]
