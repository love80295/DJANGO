from django.shortcuts import render

# Create your views here.
def Course(req):
    return render(req , 'student/course.html')
