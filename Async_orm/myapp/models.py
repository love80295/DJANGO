from django.db import models

# Create your models here.
class Student(models.Model) :
    name = models.CharField(max_length=234)
    age = models.IntegerField()
    email = models.EmailField(max_length=374)

    def __str__(self):
        return self.name

