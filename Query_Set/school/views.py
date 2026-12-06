from django.shortcuts import render
from school.models import Student , Teacher
from django.db.models import Q
# Create your views here.
# these are all the methods for database which return query set
# def Home(request) :
#    # all_data = Student.objects.all()
#    # all_data = Student.objects.filter(marks = 124)
#    # all_data = Student.objects.exclude(marks = 124)
#     all_data = Student.objects.order_by('marks')
#     print("all_data" , all_data)
#     return render(request , 'school/home.html' , {'all_data' : all_data})

# no query set
def Home(req):
   # student_data = Student.objects.get(pk=1)
   # student_data = Student.objects.order_by('name').first()
  # student_data = Student.objects.create(name = 'love' , roll = 122345 , city = 'mathura' , marks = 124 , pass_date = '2028-5-6')
   student_data = Student.objects.filter(pk=1).update(name = 'sudarshan')
   print("student_data" , student_data)
   return render(req , 'school/home.html' , {'student' : student_data} )