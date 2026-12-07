from django.http import HttpResponse
from django.shortcuts import render
from django.views import generic
from .models import Author, Book, Genre, BookInstance
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin



def index(request):

    num_visits = request.session.get('num_visits', 0)
    num_visits += 1
    request.session['num_visits'] = num_visits

    books = Book.objects.all()

    context = {
        "page_title": "Місцева бібліотека",
        "message": "Книги та автори бібліотеки",
        "num_books": books.count(),
        "num_authors": Author.objects.count(),
        "num_genres": Genre.objects.count(),
        "books": books,
        "num_instances": BookInstance.objects.count(),
        "num_available": BookInstance.objects.filter(status="a").count(),
        "num_visits": num_visits,
    }

    return render(request, "catalog/index.html", context)

class BookListView(generic.ListView):
    model = Book
    ordering = ["title"]
    paginate_by = 2

class BookDetailView(generic.DetailView):
    model = Book

class AuthorListView(generic.ListView):
    model = Author
    ordering = ["last_name", "first_name"]
    paginate_by = 2

class AuthorDetailView(generic.DetailView):
    model = Author

class MyBooksView(LoginRequiredMixin, generic.ListView):
    model = BookInstance
    template_name = "catalog/loan_list.html"
    context_object_name = "copies"
    extra_context = {"page_title": "Мої книги"}
    paginate_by = 10

    def get_queryset(self):
        return BookInstance.objects.filter(
            borrower=self.request.user,
            status="o",
        ).order_by("due_back", "pk")


class AllLoansView(PermissionRequiredMixin, generic.ListView):
    model = BookInstance
    template_name = "catalog/loan_list.html"
    context_object_name = "copies"
    extra_context = {"page_title": "Всі видачі"}
    paginate_by = 10
    permission_required = "catalog.can_view_all_loans"

    def get_queryset(self):
        return BookInstance.objects.filter(
            status="o",
        ).order_by("due_back", "pk")