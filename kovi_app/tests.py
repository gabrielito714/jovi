from django.test import TestCase
from django.urls import reverse

from .forms import ClienteRegistroForm
from .models import ClienteRegistro


class ClienteRegistroTests(TestCase):
    def test_form_is_valid_with_required_fields(self):
        form = ClienteRegistroForm(
            data={
                "nombre_completo": "Ana Torres",
                "telefono": "987654321",
                "correo": "ana@example.com",
                "fecha_cumpleanos": "1990-05-15",
                "comentario": "Quiero un pedido especial",
            }
        )
        self.assertTrue(form.is_valid())

    def test_form_rejects_missing_required_fields(self):
        form = ClienteRegistroForm(data={"correo": "ana@example.com"})
        self.assertFalse(form.is_valid())
        self.assertIn("nombre_completo", form.errors)
        self.assertIn("telefono", form.errors)

    def test_home_view_renders_form_and_saves_record(self):
        response = self.client.post(
            reverse("home"),
            {
                "nombre_completo": "Luis Perez",
                "telefono": "912345678",
                "correo": "luis@example.com",
                "fecha_cumpleanos": "1988-10-20",
                "comentario": "Deseo probar los shots",
            },
        )
        self.assertEqual(response.status_code, 302)
        self.assertEqual(ClienteRegistro.objects.count(), 1)
