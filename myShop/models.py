from django.db import models

class Product(models.Model):
    title = models.CharField(max_length=100)
    image = models.ImageField()
    descriptions = models.TextField(blank=True)
    currency = models.CharField(max_length=10)
    price = models.PositiveIntegerField()
    weight = models.FloatField(blank=True, null=True)
    video_url = models.URLField(blank=True, null=True)
    

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} [{self.created_at}]"

class SerialNumber(models.Model):
    product_choice = models.OneToOneField(Product, on_delete=models.CASCADE)
    number = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.product_choice.title} | SKU: {self.number}"

class ProductComment(models.Model):
    product_choice = models.ForeignKey(Product, on_delete=models.CASCADE, related_name="comment")
    descriptions = models.TextField()

    def __str__(self):
        return f"PComment - {self.product_choice.title}"


