from django.shortcuts import render

# Create your views here.

def Set(req) :
    req.session['fname'] = 'love'
    return render(req , 'student/setsession.html')
def Get(req) :
    # first_name = req.session['fname']
    first_name = req.session.get('fname')
    return render(req , 'student/getsession.html' , {'fname' : first_name})
def Del(request) : 
    if 'fname' in request.session :
        del request.session['fname']
    return render(request , 'student/delsession.html')
def Flush(req) : 
    req.session.flush()
    return render(req , 'student/flushsession.html')
def SessionMethodsInView(req) : 
    keys = req.session.keys()
    print(keys)
    age = req.session.setdefault('age' , 19)
    print(age)
    return render(req , 'student/sessionmethodsinview.html')
def Clear(req) : 
    req.session.clear()
    return render(req , 'student/sessionclear.html')
def SetTestCookie(req) : 
    req.session.set_test_cookie()
    return render(req , 'student/settestcookie.html')