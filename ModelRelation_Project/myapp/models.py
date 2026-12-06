from django.db import models
from django.contrib.auth.models import User
# Create your models here.

class Page(models.Model) :
    user = models.OneToOneField(User , on_delete=models.CASCADE)
    pname = models.CharField(max_length=255)
    pcat = models.CharField(max_length=255)
    ppublished = models.DateField()

class Post(models.Model) :
     user = models.ForeignKey(User , on_delete=models.CASCADE)
     title = models.CharField(max_length=255)
     ptcat = models.CharField(max_length=255)
     ptpublished = models.DateField()

class Song(models.Model) :
     user = models.ManyToManyField(User)
     stitle = models.CharField(max_length=255)
     sduuration = models.IntegerField(max_length=255)