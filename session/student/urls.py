from django.urls import path 
from student import views
urlpatterns = [
    path('set/' , views.Set , name='Set'),
    path('get/' , views.Get , name='Get'),
    path('del/' , views.Del , name='Del'),
    path('flush/' , views.Flush , name='Flush'),
    path('methods/' , views.SessionMethodsInView , name='Methods'),
    path('clear/' , views.Clear , name='Clear'),
    path('settest/' , views.SetTestCookie , name='settest'),

]