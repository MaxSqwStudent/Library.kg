from django.db import models
from django.core.validators import MaxValueValidator, MinValueValidator

# MANY TO MANY
class Cloth(models.Model):
    title = models.CharField(max_length=100)
    size = models.CharField(max_length=5, default="L")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} | size: {self.size} | {self.created_at}"

class Buyer(models.Model):
    name = models.CharField(max_length=100)
    clothes = models.ManyToManyField(Cloth, blank=True, related_name="buyer")

    def __str__(self):
        return self.name


# ONE TO ONE
class Article(models.Model):
    cloth_choice = models.OneToOneField(Cloth, on_delete=models.CASCADE)
    article_code = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.cloth_choice} - ART: {self.article_code}"


# ONE TO MANY

class CommentCloth(models.Model):
    cloth_choice = models.ForeignKey(Cloth, on_delete=models.CASCADE, related_name="comment")
    descriptions = models.TextField(blank=True)
    mark = models.IntegerField(default=5, validators=[MaxValueValidator(10), MinValueValidator(1)])
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.cloth_choice.title} - Оценка: {self.mark}"