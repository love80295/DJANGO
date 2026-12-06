from django.shortcuts import render , HttpResponse
from django.http import JsonResponse
from myapp.models import Product
from django.core.serializers import serialize
# Create your views here.
# def Home_view(req) : 
#     return HttpResponse("<h1> home page </h1>")

# def Home_view(req) : 
#     data = {
#         'message'  : 'home',
#         'status' : 'success',
#     }
#     return JsonResponse(data)

# def Home_view(req) : 
#     data = {
#         'message'  : 'home',
#         'status' : 'success',
#     }
#     return JsonResponse(data , status=201)

# def Home_view(req) : 
#     data = ['love','sudarshan'] # it is not dict it is list you need safe as false
#     return JsonResponse(data , safe=False)

# def Home_view(req) : 
#     data = {
#         'message'  : 'home',
#         'status' : 'success',
#     }
#     response = JsonResponse(data)
#     response['X-custom-header'] = 'custom value'
#     return response
# def Home_view(req) : 
#     products = serialize('json' , Product.objects.all());
#     return JsonResponse(products , safe=False)

def Home_view(req) : 
    products = list(Product.objects.values('name' , 'price'))
    return JsonResponse(products , safe=False)