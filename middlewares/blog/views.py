from django.shortcuts import render
from django.template.response import TemplateResponse
# Create your views here.

def Home(req) :
    print('home view')
    return render(req , 'blog/home.html')
def Math(req) : 
    print('Math view')
    a = 10/2
    return render(req , 'blog/math.html' , {"a" : a})
def User_info(req) : 
    print('User view')
    context = {'name' : 'love'}
    return TemplateResponse(req , 'blog/user.html' , context)