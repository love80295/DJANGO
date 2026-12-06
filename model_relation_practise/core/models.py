from django.db import models

# Create your models here.

class BaseModel(models.Model):
    name = models.CharField(max_length=123)
    age = models.IntegerField() 
    join_date = models.DateField()

    class Meta :
        abstract = True


class Student(BaseModel):
    fees = models.IntegerField()
    join_date = None

class Teacher(BaseModel):
    salary = models.IntegerField()

class Contracter(BaseModel ):
    wages = models.IntegerField()
    join_date = models.DateTimeField()

