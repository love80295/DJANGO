from django.db import models

# Create your models here.
Gender_Choices = [
    ('M' , 'M'),
    ('F' , 'F'),
    ('O' , 'O'),
]
class Student(models.Model) :
    name = models.CharField(max_length=15)
    email = models.EmailField()
    age = models.IntegerField()
    gender = models.CharField(max_length=1 , choices=Gender_Choices)
    phone  = models.CharField(max_length=10)
    dob = models.DateField()
