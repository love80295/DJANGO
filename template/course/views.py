from django.shortcuts import render
def learn(request) :
    return render(request , 'course/django.html')
def learn1(request) :
    dic = {'cname' : 'mastery'}
    return render(request , 'course/fast.html' , context=dic)
# Create your views here.
