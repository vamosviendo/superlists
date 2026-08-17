from django import forms

from listas.models import Item

EMPTY_ITEM_ERROR = "No puede haber items vacíos en la lista."
DUPLICATE_ITEM_ERROR = "Ya tenés esto en su lista"


class ItemForm(forms.Form):
    texto = forms.CharField(
        error_messages={"required": EMPTY_ITEM_ERROR},
        required=True,
    )

    def save(self, lista):
        if self.is_valid():
            return Item.objects.create(
                lista=lista,
                texto=self.cleaned_data['texto']
            )


class ExistingListItemForm(ItemForm):
    def __init__(self, lista, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.lista = lista

    def clean_texto(self):
        texto = self.cleaned_data["texto"]
        if self.lista.item_set.filter(texto=texto).exists():
            raise forms.ValidationError(DUPLICATE_ITEM_ERROR)
        return texto

    def save(self, *args, **kwargs):
        return super().save(lista=self.lista)
