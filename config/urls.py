from django.contrib import admin
from django.urls import path
from django.http import HttpResponse

def ana_sayfa(request):
    return HttpResponse("""
    <h1>Global Kütüphane</h1>
    <p>Kütüphane otomasyon sistemi hazırlanıyor.</p>
    """)

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", ana_sayfa),
]
