from django.db import models

# Create your models here.

# here we create a abstract model

class baseModel(models.Model) :
    name = models.CharField(max_length=75)
    age = models.IntegerField()
    sex = models.CharField(max_length=1)

    class Meta :
        abstract = True

class student(baseModel) :
    fees = models.CharField(max_length=6)

class teacher(baseModel) :
    salary = models.CharField(max_length=6)


# multi table inhgeritence

class ExamCenter(models.Model) :
    center_name = models.CharField(max_length=766)
    cenetr_city = models.CharField(max_length=455)

class Candidate(ExamCenter) :
    name = models.CharField(max_length=64)
    roll = models.IntegerField()

# proxy model 

class Product(models.Model) :
    name = models.CharField(max_length=65)
    price  = models.IntegerField()
    stock = models.IntegerField()

class Discount(Product) :
    class Meta :
        proxy = True