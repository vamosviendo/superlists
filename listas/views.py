from django.shortcuts import render, redirect

from listas.models import Item


# Create your views here.


def home_page(request):
    return render(request, "home.html")


def nueva_lista(request):
    Item.objects.create(texto=request.POST["item_text"])
    return redirect("/listas/la-unica-lista-del-mundo/")


def view_lista(request):
    items = Item.objects.all()
    return render(request, "lista.html", {"items": items})
