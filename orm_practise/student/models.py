from django.db import models

# Create your models here.
GENDER_CHOICES = [
    ('M' , 'Male'),
    ('F' , 'Female'),
    ('O' , 'Other'),
]
class Student(models.Model):
    name = models.CharField(max_length=45)
    email = models.EmailField(verbose_name='Email')
    age = models.PositiveIntegerField()
    gender = models.CharField(max_length=1 , choices=GENDER_CHOICES)
    phone = models.CharField(max_length=12)
    is_active = models.BooleanField()
    date_of_birth = models.DateField(verbose_name='DOB')
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.name

class Teacher(models.Model):
    name = models.CharField(max_length=70)
    empnum = models.IntegerField(unique=True, null=False)
    city = models.CharField(max_length=70)
    salary = models.IntegerField()
    join_date = models.DateField()

