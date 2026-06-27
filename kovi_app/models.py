from django.db import models


class ClienteRegistro(models.Model):
    nombre_completo = models.CharField(max_length=150, verbose_name="Nombre completo")
    telefono = models.CharField(max_length=20, verbose_name="Número de teléfono")
    correo = models.EmailField(blank=True, null=True, verbose_name="Correo electrónico")
    fecha_cumpleanos = models.DateField(blank=True, null=True, verbose_name="Fecha de cumpleaños")
    comentario = models.TextField(blank=True, null=True, verbose_name="Comentario")
    fecha_registro = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de registro")

    class Meta:
        ordering = ["-fecha_registro"]
        verbose_name = "Registro de cliente"
        verbose_name_plural = "Registros de clientes"

    def __str__(self):
        return self.nombre_completo
