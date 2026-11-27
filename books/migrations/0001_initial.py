from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="Book",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True,
                        primary_key=True,
                        serialize=False,
                        verbose_name="ID",
                    ),
                ),
                ("title", models.CharField(max_length=300, verbose_name="Kitap adı")),
                ("author", models.CharField(max_length=200, verbose_name="Yazar")),
                ("publisher", models.CharField(blank=True, max_length=200, verbose_name="Yayınevi")),
                ("category", models.CharField(blank=True, max_length=150, verbose_name="Kategori")),
                ("isbn", models.CharField(blank=True, max_length=20, verbose_name="ISBN")),
                ("shelf", models.CharField(blank=True, max_length=100, verbose_name="Raf")),
                ("description", models.TextField(blank=True, verbose_name="Açıklama")),
                ("added_date", models.DateTimeField(auto_now_add=True)),
            ],
            options={
                "verbose_name": "Kitap",
                "verbose_name_plural": "Kitaplar",
                "ordering": ["title"],
            },
        ),
    ]
