from django.contrib import admin
from book.models import book
# Register your models here.
@admin.register(book) 
class bookAdmin(admin.ModelAdmin) :
    list_display = ['title' , 'author' , 'isbn']