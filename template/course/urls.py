from django.urls import path
from course.views import learn , learn1
urlpatterns = [
    path('dj/' , learn),
    path('pj/' , learn1),
]