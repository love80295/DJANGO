from django.contrib import admin
from django.urls import path
from core.views import Home , create_student , update_student , delete_student

urlpatterns = [
    path('admin/', admin.site.urls),
    path('' , Home , name = 'home'),
    path('create/' , create_student , name='create_student'),
    path('update/<int:id>/' , update_student , name = 'update_student'),
    path('delete/<int:id>/' , delete_student , name = 'delete_student')
]
