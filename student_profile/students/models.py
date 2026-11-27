
from django.db import models
class Student(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    mobile = models.CharField(max_length=15, blank=True, default='')
    course = models.CharField(max_length=100)
    profile_image = models.ImageField(
        upload_to='student_images/',
        blank=True,
        null=True
    )
    status = models.BooleanField(default=True)
@property
def roll_number(self):
    return self.id
    def __str__(self):
        return self.name
class Attendance(models.Model):

    STATUS_CHOICES = [
        ('Present', 'Present'),
        ('Absent', 'Absent'),
    ]

    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE
    )

    date = models.DateField()

    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES
    )

    class Meta:
        unique_together = ('student', 'date')

    def __str__(self):
        return f"{self.student.name} - {self.date} - {self.status}"
