from django.shortcuts import render
import json
from django.http import JsonResponse
from django.views import View
from .forms import ProductForm
from .models import Product
# Create your views here.

def Home(request):
    return render(request , 'myapp/home.html')

class ProductAPI(View) :
    def get(self , request , id=None):
        if id:
            product = Product.objects.filter(id=id).values('id', 'name','price').first()
            if not product :
                return JsonResponse({'error' : 'product not found'} , status=404)
            return JsonResponse(product)
        else :
            products = list(Product.objects.values('id' , 'name' , 'price'))
            return JsonResponse(products , safe=False)
    def post(self , request):
        data = json.loads(request.body)
        form = ProductForm(data)
        if form.is_valid():
            product = form.save()
            prodict = {
                'id' : product.id,
                'name' : product.name,
                'price' : product.price,
            }
            return JsonResponse(prodict)
        else :
            return JsonResponse(form.errors , status = 404)
    def put(self , request , id):
            data = json.loads(request.body)
            product = Product.objects.get(id = id)
            form = ProductForm(data , instance=product)
            if form.is_valid():
                product = form.save()
                prodict = {
                    'id' : product.id,
                    'name' : product.name,
                    'price' : product.price,
                }
                return JsonResponse(prodict)
            else :
                return JsonResponse(form.errors , status = 404)
    def delete(self  , request , id) :
        product = Product.objects.get(id=id)
        product.delete()
        dec = {
            'message' : 'product deleted successfully',
        }
        return JsonResponse(dec)       

def product_detail_view(req , id):
    return render(req , 'myapp/product_detail.html')