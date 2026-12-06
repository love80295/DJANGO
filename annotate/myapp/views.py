from django.shortcuts import render
from django.db.models import Count , Avg , F , Sum
from myapp.models import Author , Book
# Create your views here.
def Home(req):
    # count the number of books each author has
  #  Authors = Author.objects.annotate(Count('books'))
    # customise field name
    # Authors = Author.objects.annotate(bcount = Count('books'))
    # total price for book for each author
    # Authors = Author.objects.annotate(total_price = Sum('books__price'))
    # cal final price after discount
    #books = Book.objects.annotate(final_price = F('price') - F('discount'))
    Authors = Author.objects.annotate(book_count = Count('books')).filter(book_count__gt = 1)
    print(vars(Authors[0]));
    return render(req , 'myapp/home.html')