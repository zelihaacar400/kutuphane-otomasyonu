from django.shortcuts import render
from .models import Book

def kitap_ara(request):
    query = request.GET.get("q", "").strip()

    books = Book.objects.all()

    if query:
        books = books.filter(
            title__icontains=query
        ) | books.filter(
            author__icontains=query
        ) | books.filter(
            isbn__icontains=query
        ) | books.filter(
            shelf__icontains=query
        )

    return render(request, "books/search.html", {
        "books": books,
        "query": query,
    })
