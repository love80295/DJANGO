from django.contrib import admin
from myapp.models import Student
# Register your models here.

@admin.register(Student)
class studentAdmin(admin.ModelAdmin) :
    list_display = ['name' , 'age' , 'email']
