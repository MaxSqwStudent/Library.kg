from django.contrib import admin

from cloth.models import Cloth, Buyer, Article, CommentCloth

admin.site.register(Cloth)
admin.site.register(Buyer)
admin.site.register(Article)
admin.site.register(CommentCloth)
