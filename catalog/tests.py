from django.contrib.auth.models import User
from django.test import TestCase


class CatalogTests(TestCase):
    def test_home_page(self):
        response = self.client.get("/catalog/")
        self.assertEqual(response.status_code, 200)

    def test_books_page(self):
        response = self.client.get("/catalog/books/")
        self.assertEqual(response.status_code, 200)

    def test_my_books_requires_login(self):
        response = self.client.get("/catalog/mybooks/")
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.url, "/accounts/login/?next=/catalog/mybooks/")

    def test_reader_cannot_view_all_loans(self):
        reader = User.objects.create_user(username="test_reader")
        self.client.force_login(reader)

        response = self.client.get("/catalog/loans/")
        self.assertEqual(response.status_code, 403)