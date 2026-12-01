from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse
from datetime import datetime

from book.models import Book

def about_me_view(request):
    if request.method == "GET":
        return HttpResponse("Меня зовут Максат.")

def love_authors_view(request):
    if request.method == "GET":
        return HttpResponse("Мои любимые писатели: \n\n Пушкин\nЛавкрафт\nДостоевский")

def live_time_view(request):
    if request.method == "GET":
        live_time = datetime.now()
        return HttpResponse(live_time)

def book_view(request):
    if request.method == "GET":
        book = Book.objects.all().order_by("-id")
    return render(request, 'book_list.html', {'book_list': book})

def book_detail_view(request, id):
    if request.method == "GET":
        book_id = get_object_or_404(Book, id=id)
    return render(request, 'book_detail.html', {'book_id': book_id})