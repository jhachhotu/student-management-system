from django.db import models
from students.models import Student
from courses.models import Course

class Grade(models.Model):
    GRADE_CHOICES = [
        ("A", "Excellent"),
        ("B", "Good"),
        ("C", "Average"),
        ("D", "Below Average"),
        ("F", "Fail"),
    ]

    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name="grades")
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="grades")
    grade = models.CharField(max_length=2, choices=GRADE_CHOICES)
    remarks = models.TextField(blank=True, null=True)

    class Meta:
        unique_together = ('student', 'course')

    def __str__(self):
        return f"{self.student.name} - {self.course.name}: {self.grade}"