from django.contrib import admin
from myapp.models import Post , Song , Page
# Register your models here.
@admin.register(Page)
class PageAdmin(admin.ModelAdmin) :
    list_display = ['pname' , 'pcat' , 'ppublished' , 'user']

@admin.register(Post)
class PostAdmin(admin.ModelAdmin) :
    list_display = ['title' , 'ptcat' , 'ptpublished' , 'user']

@admin.register(Song)
class SongAdmin(admin.ModelAdmin) :
    list_display = ['stitle' , 'sduuration']
    