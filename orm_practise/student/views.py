from django.shortcuts import render
from .models import Student , Teacher
from datetime import date
from django.db.models import Avg , Sum , Count , Min , Max , Q
# Create your views here.

def Home(req) :
    # data = Student.objects.all()
    # data = Student.objects.filter(age=20)
    # data = Student.objects.exclude(age=48)
    #data = Student.objects.order_by('date_of_birth')[0:5].values()
    #  data = Student.objects.distinct().values()
    # data = Student.objects.dates('date_of_birth' , 'year').filter(date_of_birth__year=2002).values()
    # data1 = Student.objects.values('name')
    # data2 = Teacher.objects.values('name')
    # data = data1.union(data2)
    # data1 = Student.objects.values('name')
    # data2 = Teacher.objects.values('name')
    # data = data1.intersection(data2)
    # data = Student.objects.filter(name='Deborah Brown' , gender = 'F').values()
    # data = Student.objects.get(pk=1)
    # data = Student.objects.order_by('name').first()
    # data = Student.objects.order_by('name').last()
    # data = Student.objects.latest('created_at')
    # data = Student.objects.earliest('created_at')
    # one_data = Student.objects.get(id=1)
    # ans = Student.objects.filter(pk=one_data.pk).exists()
    # print(ans)
    # data = Student.objects.filter(id=1).update(name='asdfghjk') 
    # data = Student.objects.filter(id=1).delete()
    # data = Student.objects.all().count()
    # data = Student.objects.filter(name__contains = 'a').count()
    # print(data)
    # data = Student.objects.all()
    # data = Student.objects.filter(name__contains = 'a')
    # data = Student.objects.filter(age__gte = 24)
    # data = Student.objects.filter(age__lte = 24)
    # data = Student.objects.filter(name__istartswith = 'd')
    # data = Student.objects.filter(date_of_birth__exact = date(2005 , 6 , 8))
    # data = Student.objects.filter(date_of_birth__year__gte = 2003)
    # data = Student.objects.filter(date_of_birth__month = 4)
    # data = Student.objects.filter(date_of_birth__day = 4)
    # data = Student.objects.filter(date_of_birth__quarter__gt = 1 , date_of_birth__quarter__lt = 3)
    data = Student.objects.all().aggregate(Avg('age'))
    print(data)



    return render(req , 'student/home.html' , {'student':data})
