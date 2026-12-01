from django.contrib import admin

from myShop.models import ProductComment, SerialNumber, Product

admin.site.register(Product)
admin.site.register(SerialNumber)
admin.site.register(ProductComment)
