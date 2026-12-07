from django.db import models
from django.conf import settings

class Author(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)

    def __str__(self):
        return self.first_name + " " + self.last_name


class Genre(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Book(models.Model):
    title = models.CharField(max_length=100)
    author = models.ForeignKey(Author, on_delete=models.PROTECT)
    summary = models.TextField(blank=True)
    isbn = models.CharField(blank=True)
    genre = models.ManyToManyField(Genre)

    def __str__(self):
        return self.title

class BookInstance(models.Model):
    book = models.ForeignKey(Book, on_delete=models.PROTECT)
    imprint = models.CharField(null=True, max_length=200)
    due_back = models.DateField(null=True, blank=True)
    STATUS_CHOICES = [
        ("m", "На обслуговуванні"),
        ("o", "Видано читачеві"),
        ("a", "Доступний"),
        ("r", "Зарезервовано"),
    ]
    status = models.CharField(
        max_length=1,
        choices=STATUS_CHOICES,
        default="m",
    )
    borrower = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
    )

    class Meta:
        permissions = [
            ("can_view_all_loans", "Can view all loans"),
        ]

    def __str__(self):
        return self.book.title + " примірник №" + str(self.id)

