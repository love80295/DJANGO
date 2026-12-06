from django.shortcuts import render,redirect
from book.forms import bookForm
from book.models import book
from django.contrib import messages
# Create your views here.
def create_book(req) :
    if req.method == 'POST' :
        form = bookForm(req.POST)
        if form.is_valid() :
            form.save()
            messages.success(req , 'your book is saved successfull')
            return redirect('book-create')

    else :
        form = bookForm()
    return render(req , 'book/book_form.html' , {'form' : form})
def book_list(req) :
    books = book.objects.all()
    return render(req , 'book/book_list.html' , {'books':books})
def book_detail(req , pk) :
    books = book.objects.get(pk=pk)
    return render(req , 'book/book_detail.html' , {'book' : books})
def book_update(req , pk) :
    books = book.objects.get(pk=pk)
    if req.method == 'POST' :
        form = bookForm(req.POST,instance=books)
        if form.is_valid() :
            form.save();
            messages.success(req , 'book updated successfully')
            return redirect('book-update' , pk = books.pk)
    else :
        form = bookForm(instance=books)
    return render(req , 'book/book_form.html' , {'form' : form})
def book_delete(req , pk) :
    books = book.objects.get(pk=pk)
    books.delete()
    messages.success(req , 'book deleted successfully')
    return redirect('book-list')