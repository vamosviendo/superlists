from django.shortcuts import render, redirect

from listas.forms import ExistingListItemForm, ItemForm
from listas.models import Lista


# Create your views here.


def home_page(request):
    return render(request, "home.html", {"form": ItemForm()})


def nueva_lista(request):
    form = ItemForm(data=request.POST)
    if form.is_valid():
        nulist = Lista.objects.create()
        form.save(lista=nulist)
        return redirect(nulist)
    else:
        return render(request, "home.html", {"form": form})


def view_lista(request, lista_id):
    nuestra_lista = Lista.objects.get(id=lista_id)
    form = ExistingListItemForm(lista=nuestra_lista)

    if request.method == "POST":
        form = ExistingListItemForm(lista=nuestra_lista, data=request.POST)
        if form.is_valid():
            form.save()
            return redirect(nuestra_lista)

    return render(request, "lista.html", {"lista": nuestra_lista, "form": form})
