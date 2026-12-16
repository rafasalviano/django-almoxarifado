#persistent data

from django.db import models
from django.core.validators import MinValueValidator
from decimal import Decimal


class Produto(models.Model):
    codigo = models.PositiveIntegerField(unique=True)
    nome = models.CharField(max_length=120)
    quantidade = models.PositiveIntegerField(default=0)

    preco = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(Decimal("0.00"))]
    )

    imagem = models.FileField(
        upload_to="produtos/",
        blank=True
    )

    def __str__(self):
        return self.nome

    #produto inherits from models.Model
    # posso instanciar e fazer produto.save() → usar métodos herdados
