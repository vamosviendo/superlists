from django.core.exceptions import ValidationError
from django.shortcuts import render, redirect

from listas.forms import ItemForm
from listas.models import Item, Lista


# Create your views here.


def home_page(request):
    # return render(request, "home.html", {"form": ItemForm()})
    return render(request, "home.html")


def nueva_lista(request):
    nulist = Lista.objects.create()
    item = Item.objects.create(texto=request.POST["item_text"], lista=nulist)

    try:
        item.full_clean()
        item.save()
    except ValidationError:
        nulist.delete()
        error = "No se admiten items vacíos en la lista"
        return render(request, "home.html", {"error": error})

    return redirect(nulist)


def view_lista(request, lista_id):
    nuestra_lista = Lista.objects.get(id=lista_id)
    error = None

    if request.method == "POST":
        try:
            item = Item(texto=request.POST["item_text"], lista=nuestra_lista)
            item.full_clean()
            item.save()
            return redirect(nuestra_lista)
        except ValidationError:
            error = "No se admiten items vacíos en la lista"

    return render(
        request,
        "lista.html",
        {"lista": nuestra_lista, "error": error}
    )
