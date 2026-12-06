from django.shortcuts import render
from blog.models import Post
# Create your views here.
from django.core.paginator import Paginator
 
def Post_list(req) :
    all_post = Post.objects.all()
    paginator = Paginator(all_post , per_page=1) # it needs two fields one is query set and another one is number of content to show in one page
    page_number = req.GET.get('page') # yaha hum url se page number  nikalte he 
    page_obj = paginator.get_page(page_number) # us page par jitni post he saari nikal kar laao
    return render(req , 'blog/home.html' , {'page_obj' : page_obj})