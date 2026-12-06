from django.db import models

# Create your models here.
class profile(models.Model) :
    name=models.CharField(max_length=70)
    Email=models.EmailField(max_length=255)
    City=models.CharField(max_length=40)
    roll=models.IntegerField()
    state=models.CharField(max_length=70)
