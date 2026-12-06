from django.shortcuts import render
# Create your views here.
def Home(req) :
    return render(req , 'core/home.html')
