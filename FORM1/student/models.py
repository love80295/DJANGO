from django.db import models

# Create your models here.
class profie(models.Model) :
    first_name = models.CharField(max_length=345)
    last_name = models.CharField(max_length=345)
    pin_code = models.IntegerField()

