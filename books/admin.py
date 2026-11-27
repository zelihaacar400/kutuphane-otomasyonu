from django.contrib import admin
from .models import Book


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ("title", "author", "publisher", "category", "shelf")
    search_fields = ("title", "author", "publisher", "isbn")
    list_filter = ("category", "publisher")
    ordering = ("title",)
