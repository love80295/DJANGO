from course.views import  learn_django , learn_python
from django.urls import path
urlpatterns = [
    path('dj/' , learn_django , name = "django"),
    path('py/' , learn_python , name = "python"),
]