from django.shortcuts import render
from student.models import profile
# Create your views here.
def all_data(req) :
    student = profile.objects.all()
    return render(req , 'student/all.html' , {'stu' : student})
def single_data(req) :
    student = profile.objects.get(pk=1)
    return render(req , 'student/single.html' , {'stu' : student})
