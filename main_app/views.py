from django.shortcuts import render, redirect
from django.views.generic import ListView, DetailView, UpdateView, DeleteView
from django.views.generic.edit import CreateView
from django.urls import reverse_lazy
from .models import Book
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.contrib.auth.mixins import LoginRequiredMixin


# Create your views here.
def home(request): 
    return render(request, 'home.html')

def signup(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            #does 3 things. creates a new user row in the db, hashes pword, returns saved user object
            user = form.save()
            #auto login step, attaches a session cookie to the response saying this browser is now authenticated to this user
            login(request, user)
            return redirect('book-index')
    else:
        form = UserCreationForm()
    return render(request, 'registration/signup.html', {'form': form})


class BookList(LoginRequiredMixin, ListView):
    model = Book

    #by default listview runs Book.objects.all, overridiyng get_queryset returns a filtered query
    def get_queryset(self):
        #ORM equiv of where user_id = current_user
        #on the book table, give me the rows where the user field matches the currently logged in user 
        return Book.objects.filter(user=self.request.user)

class BookDetail(LoginRequiredMixin, DetailView):
    model = Book

    def get_queryset(self):
        return Book.objects.filter(user=self.request.user)

#
class BookCreate(LoginRequiredMixin, CreateView):
    model = Book
    fields = ['name', 'author', 'genre']

    def get_queryset(self):
        return Book.objects.filter(user=self.request.user)

    def form_valid(self, form):
        #self.request.user means, the current HTTP request that this view is handling, get the logged in user
        #take the book that is about to be created (form.instance), set its user to the person whos currently logged in(self.request.user)
        form.instance.user = self.request.user
        return super().form_valid(form)

#UpdateView doesn't need a new template as it defaults to the same book_form.html that createview uses.
#hecause both just render a form for a Book, django pre fills form with existing books data

class BookUpdate(LoginRequiredMixin, UpdateView):
    model = Book
    fields = ['name', 'author', 'genre']

    def get_queryset(self):
        return Book.objects.filter(user=self.request.user)


class BookDelete(LoginRequiredMixin, DeleteView):
    model = Book
    success_url = reverse_lazy('book-index')

    def get_queryset(self):
        return Book.objects.filter(user=self.request.user)
