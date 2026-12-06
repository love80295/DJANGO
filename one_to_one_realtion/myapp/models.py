from django.db import models
from django.contrib.auth.models import User
# Create your models here.

# this is the one to one relation bertween profile and user table
# class profile(models.Model) :
#     user = models.OneToOneField(User , on_delete=models.CASCADE)
#     name = models.CharField(max_length=478)
#     city = models.CharField(max_length=478)

# this is the many to one relation 

# class Post(models.Model) :
#     user = models.ForeignKey(User , on_delete=models.CASCADE)
#     title = models.CharField(max_length=354)
    

# this is many to many relation 

class Song(models.Model) :
    user = models.ManyToManyField(User)
    title = models.CharField(max_length=255)