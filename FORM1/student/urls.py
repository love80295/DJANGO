from django.urls import path 
from student.views import  demo , success

urlpatterns = [
    # path('register/' , register , name='register'),
    # path('login/' , login1 , name='login1'),
    path('fullform/' , demo , name='demo' ),
    path('success/' , success , name='success'),
]