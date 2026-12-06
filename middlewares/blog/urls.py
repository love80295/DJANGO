from django.urls import path
from blog import views
urlpatterns = [
    path('' , views.Home),
    path('user/' , views.User_info),
    path('math/' , views.Math),
]