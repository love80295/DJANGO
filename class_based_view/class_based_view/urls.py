from django.contrib import admin
from django.urls import path , include
from myapp import urls
from django.views.generic.base import TemplateView
urlpatterns = [
    path('admin/', admin.site.urls),
    path('' , include('myapp.urls')),
    path('news/' , TemplateView.as_view(template_name = 'myapp/news.html') , name = 'news'),
]

