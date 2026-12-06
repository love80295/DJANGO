from django.contrib import admin
from student.models import profile
# Register your models here.

# we will create modelAdmin class
class profileAdmin(admin.ModelAdmin) :
    list_display = ('name' , 'email')
admin.site.register(profile , profileAdmin)    
