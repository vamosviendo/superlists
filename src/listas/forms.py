from django import forms

from listas.models import Item

EMPTY_ITEM_ERROR = "No puede haber items vacíos en la lista."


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

    def save(self, lista):
        self.instance.lista = lista
        return super().save()
