from django.db import models

# Create your models here.
class Post(models.Model) :
    title = models.CharField(max_length=435)
    content = models.TextField()

class Author(models.Model) :
    name = models.CharField(max_length=235)
    city  = models.CharField(max_length=423)
    