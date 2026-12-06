from django.contrib import admin
from student.models import profile
# Register your models here.
class profileAdmin(admin.ModelAdmin) :
    list_display = ('name' , 'email' , 'password')
admin.site.register(profile , profileAdmin)
