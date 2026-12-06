from django.contrib import admin
from .models import Student , Teacher


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):

    list_display = ['id' , 'email' , 'age' , 'gender' , 'phone' , 'is_active' , 'date_of_birth' , 'created_at']
@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ['id' , 'empnum' , 'city' , 'salary' , 'join_date']