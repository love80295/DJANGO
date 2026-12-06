from django.shortcuts import render , HttpResponse

# Create your views here.
def Home(req):
    return HttpResponse("home page")