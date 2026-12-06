from django.urls import path
from myapp.views import Home_view
urlpatterns = [
    path("" , Home_view , name='home'),
]