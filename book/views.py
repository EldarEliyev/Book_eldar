from django.shortcuts import render, redirect, get_object_or_404
from.models import Book
from.forms import BookForm
from.tasks import send_created_book_email

def book_list(request):
    books = Book.objects.all()
    return render(request,  "book_list.html",   {"books": books})

def create_book(request):
    if request.method == "POST":
        form = BookForm(request.POST,  request.FILES)
        if form.is_valid():
            book = form.save()
            send_created_book_email.delay(book.title)
            return redirect("book_list")
    else:
        form = BookForm()
    return render(request,  "create_book.html",  {"form": form})


def update_book(request,  pk):
    book = get_object_or_404(Book,  pk=pk)
    if request.method == "POST":
        form = BookForm(request.POST,  request.FILES,  instance=book)
        if form.is_valid():
            form.save()
            return redirect("book_list")
    else:
        form = BookForm(instance=book)
    return render(request,  "update_book.html",   {"form": form})

def delete_book(request,  pk):
    book = get_object_or_404(Book,  pk=pk)
    if request.method == "POST":
        book.delete()
        return redirect("book_list")
    return render(request,  "delete_book.html",   {"book": book})

