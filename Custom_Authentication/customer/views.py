from django.shortcuts import render , redirect
from django.http import HttpResponse
from django.contrib import messages
from django.contrib.auth.forms import PasswordChangeForm
from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required

@login_required
def customer_dashboard_view(request):
    return HttpResponse("Customer Dashboard")

@login_required
def password_change_view(request):
    if request.method == 'POST' :
        form = PasswordChangeForm(user= request.user , data = request.POST)
        if form.is_valid() :
            form.save()
            logout(request)
            messages.success(request , 'Password changes successfully')
        else :
            # handle form errors
            for field , error in form.errors.items():
                for error in errors :
                    messages.error(request , error)
                    
    else :
        form = PasswordChangeForm(user=request.user )
    return render(request , 'customer/password_change.html' , {'form' : form})
