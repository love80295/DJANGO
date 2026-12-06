from django.urls import path
from student import views
urlpatterns = [
    path('' , views.Home),
    path('course/' , views.Course),
    path('result/' , views.Result),
]