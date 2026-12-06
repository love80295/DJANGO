from django.shortcuts import render , HttpResponse
# from myapp.forms import ContactForm
from django.views import View

# Create your views here.

class MyClassView1(View) :
    def get(self , request) :
        return HttpResponse("hello class based view")

class MyClassView2(View) :
    def get(self , request) :
        return HttpResponse("<h1> hello class based view </h1>")