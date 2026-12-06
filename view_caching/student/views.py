from django.shortcuts import render
from django.views.decorators.cache import cache_page
# Create your views here.
@ cache_page(timeout=30)
def Course(req):
    return render(req , 'student/course.html')
def Home(req):
    return render(req , 'student/home.html')
def Result(req):
    return render(req , 'student/result.html')

