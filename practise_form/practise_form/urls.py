from django.contrib import admin
from django.urls import path
from check import views
urlpatterns = [
    path('admin/', admin.site.urls),
    path('' , views.Home),
    path('register/' , views.Register),
    path('users/<int:id>/' , views.User_converter),
    path('set/' , views.Set_name),
    path('get/' , views.get_name)
]
