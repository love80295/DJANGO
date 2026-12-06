from django import forms
from book.models import book

class bookForm(forms.ModelForm) : 
    class Meta :
        model = book
        fields = ['title' , 'author' , 'description' , 'genre' , 'isbn' , 'publication_date']
        widgets = {
            "publication_date": forms.DateInput(
                attrs={"type": "date"}
            )
        }