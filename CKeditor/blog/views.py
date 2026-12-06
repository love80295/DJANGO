from django.shortcuts import render
from blog.forms import createPostForm
# Create your views here.
def home(req) : 
    form = createPostForm()
    return render(req , 'blog/home.html' , {'form' : form})