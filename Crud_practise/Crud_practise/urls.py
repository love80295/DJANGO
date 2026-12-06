from django.contrib import admin
from django.urls import path
from core.views import Home , Submit_data , update_student , delete_student

urlpatterns = [
    path('admin/', admin.site.urls),
    path('' , Home , name='home'),
    path('Register/' , Submit_data , name='create_student'),
    path('update/<int:id>/' , update_student , name='update_student'),
    path('delete/<int:id>/' , delete_student , name='delete_student'),
]
