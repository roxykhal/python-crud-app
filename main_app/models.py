from django.db import models
from django.urls import reverse
from django.contrib.auth.models import User

# Create your models here.
class Book(models.Model):
    name = models.CharField(max_length=100)
    genre = models.CharField(max_length=100, default='null')
    author = models.CharField(max_length=100, default='null')
    #FIELD IS REFERENCE TO A ROW IN THE USER TABLE, uth the DB stores a user_id column on Book. When uou access book.user, django auto does the join to fetch actual User Objet
    user = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self): 
        return f"{self.name} by {self.author}"

    def get_absolute_url(self):
        return reverse('book-detail', kwargs={'pk': self.id})