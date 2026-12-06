from django.shortcuts import render

# Create your views here.
def setcookie(request) :
    response = render(request , 'student/setcookie.html')
    response.set_cookie('token'  , '123432252')
    return response
def delcookie(request) :
    response = render(request , 'student/delcookie.html')
    response.delete_cookie('token')
    return response
def getcookie(request) :
    token = request.COOKIES.get('token')
    response = render(request , 'student/getcookie.html' , {'token' : token})
    return response
def setsighn(request) :
    response = render(request , 'student/setsighn.html')
    response.set_signed_cookie('token'  , '1234322' , salt = 'tk')
    return response
def getsighn(request) :
    token   = request.get_signed_cookie('token' , salt = 'tk' )
    response = render(request , 'student/getsighn.html')
    return response

