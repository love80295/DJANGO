from django.shortcuts import render

from django.http import HttpResponse


def seller_dashboard_view(request):
    return render(request , 'seller/dashboard.html')
