from django.urls import path
from student.views import setcookie , getcookie  , delcookie , setsighn , getsighn 

urlpatterns = [
    path('get/' , getcookie , name='getcookie'),
    path('set/' , setcookie , name='setcookie'),
    path('del/' , delcookie , name='delcookie'),
    path('sets/' , setsighn , name='setsighn'),
    path('gets/' , getsighn , name='getsighn'),
]