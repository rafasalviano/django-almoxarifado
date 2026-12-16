from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

# lista de objetos de rota, views.inicio é uma 
# referência a essa funcao, nao é um chamado pq nao tem parêntesis
urlpatterns = [
    path("", views.inicio, name="inicio"),
    path("adicionar/", views.adicionar, name="adicionar"),
    path("editar/<int:pk>", views.editar, name="editar"),
    path("remover/<int:pk>", views.remover, name="remover"),
    path("exportar/", views.exportar_csv, name="exportar"),
    path(
        "login/",
        auth_views.LoginView.as_view(
            template_name="almoxarifado/login.html"
        ),
        name="login"
    ),
    path(
        "logout/",
        auth_views.LogoutView.as_view(),
        name="logout"
    ),
]






