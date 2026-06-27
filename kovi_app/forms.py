import re

from django import forms

from .models import ClienteRegistro


class ClienteRegistroForm(forms.ModelForm):
    class Meta:
        model = ClienteRegistro
        fields = ["nombre_completo", "telefono", "correo", "fecha_cumpleanos", "comentario"]
        labels = {
            "nombre_completo": "Nombre completo",
            "telefono": "Número de teléfono",
            "correo": "Correo electrónico",
            "fecha_cumpleanos": "Fecha de cumpleaños",
            "comentario": "Comentario",
        }
        widgets = {
            "nombre_completo": forms.TextInput(
                attrs={"class": "form-control", "placeholder": "Escribe tu nombre completo"}
            ),
            "telefono": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "71234567",
                    "inputmode": "numeric",
                    "pattern": "[0-9]{8,9}",
                    "maxlength": "9",
                    "autocomplete": "tel",
                }
            ),
            "correo": forms.EmailInput(
                attrs={"class": "form-control", "placeholder": "correo@ejemplo.com"}
            ),
            "fecha_cumpleanos": forms.DateInput(
                attrs={"class": "form-control", "type": "date"}
            ),
            "comentario": forms.Textarea(
                attrs={"class": "form-control", "rows": 4, "placeholder": "Cuéntanos qué te gustaría probar"}
            ),
        }

    def clean_telefono(self):
        telefono = self.cleaned_data.get("telefono", "").strip()
        if not telefono:
            raise forms.ValidationError("El teléfono es obligatorio.")

        if not re.fullmatch(r"\d{8,9}", telefono):
            raise forms.ValidationError("Ingresa solo números de Bolivia, sin espacios ni código de país.")

        return telefono
