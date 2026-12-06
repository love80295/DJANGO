from django.shortcuts import render
from django.contrib import messages
# Create your views here.
def home(req) : 
    # messages.add_message(req , messages.SUCCESS , 'your account created successfully') # this is one way to add message
    messages.success(req , 'this is the success message') # this is the another way to add message
    messages.debug(req , 'this is debug') # to get debug you need its level
    print(messages.get_level(req))
    messages.set_level(req , messages.DEBUG)
    print(messages.get_level(req))
    messages.debug(req , 'this is debug after set')
    return render(req , 'student/home.html')

def profile(req , my_id) :
    student = {'id' : my_id}
    return render(req ,'student/profile.html' , student)
