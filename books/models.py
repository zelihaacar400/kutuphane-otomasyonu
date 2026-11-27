from django.db import models


class Book(models.Model):
    title = models.CharField(max_length=300, verbose_name="Kitap adı")
    author = models.CharField(max_length=200, verbose_name="Yazar")
    publisher = models.CharField(max_length=200, blank=True, verbose_name="Yayınevi")
    category = models.CharField(max_length=150, blank=True, verbose_name="Kategori")
    isbn = models.CharField(max_length=20, blank=True, verbose_name="ISBN")
    shelf = models.CharField(max_length=100, blank=True, verbose_name="Raf")
    description = models.TextField(blank=True, verbose_name="Açıklama")
    added_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Kitap"
        verbose_name_plural = "Kitaplar"
        ordering = ["title"]
