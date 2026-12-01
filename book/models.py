from django.db import models

class Book(models.Model):

    title = models.CharField(max_length=100,
                             verbose_name="Введите заголовок")

    image_1 = models.ImageField(verbose_name="Выберите картинку 1")

    image_2 = models.ImageField(verbose_name="Выберите картинку 2")

    description = models.TextField(verbose_name="Введите описание",
                                   blank=True)

    GENRE = (
        ("Фантастика", "Фантастика"),
        ("Фентези", "Фентези"),
        ("Ужасы", "Ужасы"),
        ("Драма", "Драма"),
        ("Комедия", "Комедия"),
        ("Другое", "Другое"),
    )

    genre = models.CharField(verbose_name="Выберите жанр",
                             choices=GENRE,
                             default="Другое",
                             max_length=100)

    audio_book = models.URLField("Введите ссылку на аудио версию")

    author = models.CharField(max_length=100,
                              verbose_name="Введите автора")

    count_pages = models.PositiveIntegerField(verbose_name="Введите количество страниц")

    create_data_book = models.DateField(verbose_name="Выберите дату создания книги")

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} | [{self.created_at}]"

    class Meta:
        verbose_name = 'книга'
        verbose_name_plural = 'книги'