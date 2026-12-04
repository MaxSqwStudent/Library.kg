"""
URL configuration for main project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path

from django.conf import settings
from django.conf.urls.static import static

from book.views import (about_me_view, love_authors_view, live_time_view, book_view, book_detail_view,
                        create_book_view, update_book_view, delete_book_view)
from cloth.views import cloth_view
from myShop.views import product_list_view, product_detail_view

urlpatterns = [
    path('admin/', admin.site.urls),
    path('about_me/', about_me_view),
    path('love_authors/', love_authors_view),
    path('live_time/', live_time_view),
    path('book/', book_view),
    path('create_book/', create_book_view),
    path('book/<int:id>/', book_detail_view),
    path('book/<int:id>/update/', update_book_view),
    path('book/<int:id>/delete/', delete_book_view),


    path('cloth_list/', cloth_view),

    path('product/', product_list_view),
    path('product/<int:id>/', product_detail_view)
]

urlpatterns += static(settings.MEDIA_URL,
                      document_root=settings.MEDIA_ROOT)