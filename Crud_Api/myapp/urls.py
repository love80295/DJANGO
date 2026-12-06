from django.urls import path
from myapp.views import Home , ProductAPI , product_detail_view
urlpatterns = [
    path('' , Home , name='home'),
    path('api/products/' , ProductAPI.as_view() , name='products'),
    path('api/products/<int:id>/' , ProductAPI.as_view() , name='products'),
    path('product/<int:id>/' , product_detail_view , name='product_detail'),
]