from django.contrib import admin

from .models import ClienteRegistro


@admin.register(ClienteRegistro)
class ClienteRegistroAdmin(admin.ModelAdmin):
    list_display = ("nombre_completo", "telefono", "correo", "fecha_registro")
    search_fields = ("nombre_completo", "telefono")
    list_filter = ("fecha_registro",)
    ordering = ("-fecha_registro",)
