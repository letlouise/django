from django.shortcuts import render
from django.http import HttpResponse
from .models import TodoItem

def home(request):
    return render(request, "home.html")

def todos(request):
    item = TodoItem.objects.all()
    return render(request, "todos.html", {"todos": item })