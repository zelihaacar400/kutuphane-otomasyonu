from django.contrib import admin
from django.urls import path
from books.views import kitap_ara

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", kitap_ara, name="ana_sayfa"),
]
