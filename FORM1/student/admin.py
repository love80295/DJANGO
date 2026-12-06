from django.contrib import admin
from student.models import profie
# Register your models here.
@admin.register(profie)
class profileAdmin(admin.ModelAdmin) :
    list_display = ('first_name' , 'last_name' , 'pin_code')
