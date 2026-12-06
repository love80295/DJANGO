from django.shortcuts import render
from django.http import HttpResponse , HttpRequest
from check.forms import Registration
# Create your views here.
def Home(req):
    return render(req , 'check/home.html')

def Register(req) :
    if req.method == 'POST' :
        form = Registration(req.POST)
        if form.is_valid() :
            form.save()
            return render(req , 'check/confirm.html')
    else :
        form = Registration()
    return render(req , 'check/form.html' , {'form' : form})

def User_converter(req , id):
    return HttpResponse(f"this is the {id}")

def Set_name(req) :
    response = render(req , 'check/set.html')
    response.set_cookie("name" , "love" , max_age=60*60)
    return response

def get_name(req):
    name = req.COOKIES.get("name" , "guest")
    return render(req , "check/get.html" , {'name' : name})
    