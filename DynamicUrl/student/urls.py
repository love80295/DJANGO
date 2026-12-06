from django.urls import path
from student.views import home , profile
urlpatterns = [
    path('' , home , name='home'),
    # path('profile/<my_id>' , profile , name='profile'), # here my_id is trated as a string 
    path('profile/<int:my_id>' , profile , name='profile'),
]