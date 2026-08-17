from django import forms

from listas.models import Item

EMPTY_ITEM_ERROR = "No puede haber items vacíos en la lista."
DUPLICATE_ITEM_ERROR = "Ya tenés esto en su lista"


class ItemForm(forms.models.ModelForm):
    class Meta:
        model = Item
        fields = ("texto", )
        widgets = {
            "texto": forms.widgets.TextInput(
                attrs={
                    "placeholder": "Ingrese una tarea",
                    "class": "form-control form-control-lg",
                }
            ),
       }
        error_messages = {
            "texto": {
                "required": EMPTY_ITEM_ERROR,
            }
        }

    def is_valid(self):
        result = super().is_valid()
        if not result:
            self.fields["texto"].widget.attrs["class"] += " is-invalid"
        return result

    def save(self, lista):
        self.instance.lista = lista
        return super().save()


class ExistingListItemForm(ItemForm):
    def __init__(self, lista, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.instance.lista = lista

    def clean_texto(self):
        texto = self.cleaned_data["texto"]
        if self.instance.lista.item_set.filter(texto=texto).exists():
            raise forms.ValidationError(DUPLICATE_ITEM_ERROR)
        return texto

    def save(self, *args, **kwargs):
        return forms.models.ModelForm.save(self, *args, **kwargs)
