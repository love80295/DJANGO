from django.urls import path
from student.views import demo , success

urlpatterns = [
    path('fullform/', demo , name='fullform'),
    path('success/', success , name='success'),
]