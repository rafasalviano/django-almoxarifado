from django.contrib import admin
from .models import Produto

@admin.register(Produto)
class ProdutoAdmin(admin.ModelAdmin):
    list_display = ("codigo", "nome", "quantidade", "preco")
    search_fields = ("nome",)
    ordering = ("codigo",)





    