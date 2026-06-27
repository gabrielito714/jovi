from django.urls import path

from .views import (
    exito,
    home,
    usuario_login,
    usuario_logout,
    usuario_registros,
)

urlpatterns = [
    path("", home, name="home"),
    path("exito/", exito, name="exito"),
    path("usuario/login/", usuario_login, name="usuario_login"),
    path("usuario/logout/", usuario_logout, name="usuario_logout"),
    path("usuario/registros/", usuario_registros, name="usuario_registros"),
]
