from django.contrib import admin
from django.urls import path
from blog.views import Post_list
urlpatterns = [
    path('admin/', admin.site.urls),
    path('' , Post_list , name='home')
]
