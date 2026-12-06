from django.shortcuts import render
from django.views import View
from myapp.models import Student
from django.views.generic.list import ListView

# this was about list view
class AllStudentView(View) :
    def get(self , request) :
        all_students = Student.objects.all()
        return render(request , 'myapp/all_student.html' , {'all_students' : all_students})

class StudentListView(ListView) : # here template and context are predefined i.e modelname_list.html and context is modelname_list in lower case
    model = Student
    ordering = ['name'] # there are more functions refer book
    def get_queryset(self) :
        return Student.objects.filter(course = 'java')

