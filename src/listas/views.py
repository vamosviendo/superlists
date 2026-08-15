from django.core.exceptions import ValidationError
from django.shortcuts import render, redirect

from listas.forms import ItemForm, EMPTY_ITEM_ERROR
from listas.models import Item, Lista


# Create your views here.


def home_page(request):
    return render(request, "home.html", {"form": ItemForm()})


def nueva_lista(request):
    form = ItemForm(data=request.POST)
    if form.is_valid():
        nulist = Lista.objects.create()
        Item.objects.create(texto=request.POST["texto"], lista=nulist)
        return redirect(nulist)
    else:
        print("ERRORES:", form.errors)
        return render(request, "home.html", {"form": form})


def view_lista(request, lista_id):
    nuestra_lista = Lista.objects.get(id=lista_id)
    form = ItemForm()

    if request.method == "POST":
        form = ItemForm(data=request.POST)
        if form.is_valid():
            Item.objects.create(texto=request.POST["texto"], lista=nuestra_lista)
            return redirect(nuestra_lista)

    return render(
        request, "lista.html", {"lista": nuestra_lista, "form": form}
    )
