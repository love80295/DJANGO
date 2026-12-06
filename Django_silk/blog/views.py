from django.shortcuts import render
from blog.models import Post
# Create your views here.

def Home(req) :
    posts = Post.objects.all()
    return render(req , 'blog/home.html' , {'posts' : posts})

def Contact(req) :
    return render(req , 'blog/contact.html')