from django.db import models

# Create your models here.

class Post(models.Model) :
    title = models.CharField(max_length=436)
    desc = models.CharField(max_length=435)
    publish = models.DateTimeField()
