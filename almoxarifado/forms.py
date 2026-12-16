from django import forms
from .models import Produto


class ProdutoForm(forms.ModelForm):
    class Meta:
        model = Produto
        fields = ["codigo", "nome", "quantidade", "preco", "imagem"]

        labels = {
            "codigo": "Código de barras"
        }