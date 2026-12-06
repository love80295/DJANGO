from django.contrib import admin
# from myapp.models import profile
# from myapp.models import Post
from myapp.models import Song
# Register your models here.
# @admin.register(profile)
# class ProfileAdmin(admin.ModelAdmin) :
#     list_display = ['name' , 'city']

# @admin.register(Post)
# class ProfileAdmin(admin.ModelAdmin) :
#     list_display = ['title']

@admin.register(Song)
class SongAdmin(admin.ModelAdmin) :
    list_display = ['title']
