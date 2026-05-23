from django.db import models
from accounts.models import User

# Create your models here.
# Course
# Enrollment
# Assignment
# Grade






class Course(models.Model):
    name = models.CharField(max_length=30)
    teacher = models.ForeignKey(User, on_delete=models.CASCADE, related_name='teacher')
    price = models.PositiveIntegerField()
    
    
    def __str__(self):
        return self.name
    
    

class Enrollments(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='userenroll')
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='courseenroll')
    
    
    def __str__(self):
        return f'{self.user.username} | {self.course.name}'


class Task(models.Model):
    title = models.CharField(max_length=30)
    description = models.TextField()
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='taskcourse')
    
    def __str__(self):
        return f'{self.title}'
    
    


class Grade(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='userggrade')
    grade = models.PositiveIntegerField()
    coment = models.CharField(max_length=50)
    
    def __str__(self):
        return self.coment
    

