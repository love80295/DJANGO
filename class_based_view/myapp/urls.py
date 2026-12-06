from django.urls import path
from myapp import views
urlpatterns = [
    path('cl1/' , views.MyClassView1.as_view() , name='myClassview1'),
    path('cl2/' , views.MyClassView2.as_view() , name='myClassview2'),
]