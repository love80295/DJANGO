from django.db import models
from django.urls import reverse
from django.core.validators import MinLengthValidator , MaxLengthValidator
# Create your models here.
class book(models.Model) :
    GENRE_CHOICES = [
        ('fiction' , 'fiction'),
        ('non - fiction' , 'non - fiction'),
        ('science' , 'science'),
        ('game' , 'game'),
    ]
    title = models.CharField(max_length=255)
    author = models.CharField(max_length=255)
    description = models.TextField()
    genre = models.CharField(max_length=20 , choices=GENRE_CHOICES)
    isbn = models.CharField( 'ISBN', max_length=13 , unique=True)
    publication_date = models.DateField()
    average_rating = models.DecimalField(
        max_digits=3,
        decimal_places=2,
        validators=[MinLengthValidator(0) , MaxLengthValidator(5)],
        default=0
    ) 
    def __str__(self):
        return self.title
    def get_absolute_url(self):
        return reverse("book_detail", kwargs={"pk": self.pk})
    


