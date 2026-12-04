from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse
from datetime import datetime

from book.models import Book
from book.forms import BookForm

# CREATE
def create_book_view(request):
    if request.method == "POST":
        form_obj = BookForm(request.POST, request.FILES)
        if form_obj.is_valid():
            form_obj.save()
            return redirect('/book/')
    else:
        form_obj = BookForm()
    return render(request, 'create_book.html', {'form': form_obj})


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


# UPDATE
def update_book_view(request, id):
    book_id = get_object_or_404(Book, id=id)
    if request.method == "POST":
        form_obj = BookForm(request.POST, request.FILES, instance=book_id)
        if form_obj.is_valid():
            form_obj.save()
            return redirect('/book/')
    else:
        form_obj = BookForm(instance=book_id)
    return render(request, 'update_book.html', {'form': form_obj, 'book_id': book_id})

# DELETE

def delete_book_view(request, id):
    book_id = get_object_or_404(Book, id=id)
    book_id.delete()
    return redirect('/book/')
