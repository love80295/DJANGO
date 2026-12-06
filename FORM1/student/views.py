from django.shortcuts import render
from student.forms import  Demo
from django.http import HttpResponseRedirect
from student.models import profie
# Create your views here.
# def register(req) :
#     form = Registration()
#     return render(req , 'student/reg.html' , {'form' : form})
# def login1(req) :
#     # form = login(auto_id=True) # id will be same as the input feild
#     form = login(initial={'email' : 'abc@gmail.com'})
#     return render(req , 'student/login.html' , {'form' : form})

def demo(req) :
    if req.method== 'POST' :
        form = Demo(req.POST)
        if form.is_valid() :
            name = form.cleaned_data['first_name']
            nameLast = form.cleaned_data['last_name']
            pin = form.cleaned_data['pin_code']
            user = profie(first_name = name , last_name = nameLast , pin_code = pin)
            user.save()
            # print(name)
            return HttpResponseRedirect('/student/success/')
    else :
        form = Demo()
    return render(req  , 'student/demo.html' , {'form' : form})
def success(req) :
    return render(req , 'student/success.html')