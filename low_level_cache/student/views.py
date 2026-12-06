from django.shortcuts import render
from django.core.cache import cache
# Create your views here.
def Course(req) : 
    mv = cache.get('movie' , 'has_expired')
    if mv == 'has_expired' :
        cache.set('movie' , 'harry_potter' , 30)
    return render(req , 'student/course.html')