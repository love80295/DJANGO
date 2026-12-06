from django.db import models

# Create your models here.
class profile(models.Model) :
    name = models.CharField(max_length=745 , blank=True) # if used as blank that field is not mandatrory
    email = models.EmailField(max_length=745)
    password = models.CharField(max_length=65)

