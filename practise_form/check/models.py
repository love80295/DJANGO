from django.db import models

# Create your models here.
# name — required, minimum 3 characters
# email — valid email, duplicate email allowed nahi
# roll_number — integer, minimum 4 digits
# age — 18 se 30 ke beech
# password — minimum 8 characters
# confirm_password — password ke equal hona chahiye

class Student(models.Model) :
    name = models.CharField(max_length=155)
    email = models.EmailField()
    roll_number = models.IntegerField()
    age = models.IntegerField()
    password = models.CharField(max_length=10)