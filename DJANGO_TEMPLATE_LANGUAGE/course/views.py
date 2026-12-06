from django.shortcuts import render
from datetime import datetime

# Create your views here.
# example 1.1 with variabel { dict }
# def learn(request) :
#     return render(request , 'course/django.html' , context={'name' : 'love'})

# expamle 1.2 
# def learn(request) :
#     name = 'love'
#     course = 'B-tech'
#     duration= 12
#     total = {
#         'nm' : name,
#         'co' : course,
#         'du' : duration,
#     }
#     return render(request , 'course/django.html' , context=total)

# # example 2 (filters)

# def learn(request) :
#     name = 'love'
#     course = 'B-tech'
#     duration= 12
#     des='django is very good framework we all should learn it'
#     total = {
#         'nm' : name,
#         'co' : course,
#         'du' : duration,
#         'des' : des
#     }
#     return render(request , 'course/django.html' , context=total)

# example 3 (date and time)

# def learn(request) :
#     d = datetime.now()
#     return render(request , 'course/django.html' , context={'dt':d})

# example 4 (float format)
# def learn(request) :
    
#     return render(request , 'course/django.html' , context={'p1' : 24.123734 , 'p2' : 24.000000})

#  example 5  - > (if tag)
# def learn(request) :
#     return render(request , 'course/django.html' , context={'nm' : 'django5'})


def learn_django(req) :
    return render(req , 'course/django1.html')

def learn_python(req) :
    return render(req , 'course/python.html')
