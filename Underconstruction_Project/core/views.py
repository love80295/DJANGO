from django.shortcuts import render

# Create your views here.
def Home(req) : 
    return render(req , 'core/home.html')
def About(req) : 
    return render(req , 'core/about.html')
def Contact(req) : 
    return render(req , 'core/contact.html')
