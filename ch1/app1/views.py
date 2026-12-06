from django.shortcuts import render
from django.http import HttpResponse
def func(request) :
    return HttpResponse("hello user")
def maath(reques) :
    a = 10
    return HttpResponse(a+a)
def learn(reques ,**kwargs) :
    status = kwargs.get('status')
    return HttpResponse(f"hello {status}");
# Create your views here.
