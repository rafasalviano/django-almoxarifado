# o views handles as http requests

from django.shortcuts import render, redirect, get_object_or_404
from .forms import ProdutoForm
from .models import Produto
from django.core.paginator import Paginator
import csv
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST


@login_required
def inicio(request): # parâmetro supplied by django que contém http headers and method
    produtos = Produto.objects.order_by("codigo") # QuerySet, objeto do Django ORM → sequencia de instâncias da classe produto

    busca = request.GET.get("busca", "")

    if busca:
        produtos = produtos.filter(nome__icontains=busca)

    paginator = Paginator(produtos, 2)
    pagina = request.GET.get("page")
    produtos = paginator.get_page(pagina)

    return render(
        request,
        "almoxarifado/inicio.html",
        {"produtos": produtos, "busca": busca}
    )

@login_required
def adicionar(request):
    if request.method == 'POST':
        form = ProdutoForm(request.POST, request.FILES)
        
        # Django cria formulário cheio (na segunda rodada), que na prática é um objeto Produto com validação /adicionar/ POST
        # instanciação da classe ProdutoForm com dados da requisição HTTP
        # como ProdutoForm herda da classe ModelForm que vem do módulo forms, seu construtor aceita parâmetro request.POST
        # do tpo QueryDict, dados enviados pelo formulario pela requisição http
        # QueryDict é semelhante a um dicionário python, mas permite múltiplos valores para uma chave.
        if form.is_valid():
            form.save()
            return redirect ("inicio")
    else: # if method = GET
        form = ProdutoForm() # safari cria formulário vazio (na primeira rodada) /adicionar/ GET 
    return render(request, "almoxarifado/form.html",      # mostre um formulário vazio
                  {"form": form, "titulo": "Adicionar"})

@login_required
@require_POST
def remover(request, pk):
    produto = get_object_or_404(Produto, pk=pk) # primary key, automatic id, get_ob... retrieves 1 obj or error
    produto.delete()
    return redirect("inicio")

@login_required
def editar(request, pk):
    produto = get_object_or_404(Produto, pk=pk) # 1 #3 instancia um objeto da classe Produto a partir da PK enviada e existente no banco.
    if request.method == "POST": # 4 usuário botão, safari já captou as mudanças e enviou, agora só quer que django salve, metodo post diz isso
        form = ProdutoForm(
            request.POST,
            request.FILES,
            instance=produto
        ) # alterações, produto antigo
        if form.is_valid():
            form.save()
            return redirect("inicio")
    else:
        form = ProdutoForm(instance=produto) # 2 safari cria formulário cheio dos dados do produto a ser editado GET /editar/5 (página passiva)
    return render(request, "almoxarifado/form.html", {"form": form, "titulo": "Editar"}) # template renderiza formulário cheio

@login_required
@require_POST
def exportar_csv(request):
    produtos = Produto.objects.order_by("codigo")

    response = HttpResponse(
        content_type="text/csv; charset=utf-8"
    )

    response["Content-Disposition"] = (
        'attachment; filename="produtos.csv"'
    )

    response.write("\ufeff")

    writer = csv.writer(response, delimiter=";")

    writer.writerow([
        "Código de barras",
        "Nome",
        "Quantidade",
        "Preço",
        "Imagem"
    ])

    for p in produtos:
        writer.writerow([
            p.codigo,
            p.nome,
            p.quantidade,
            p.preco,
            p.imagem.name
        ])

    return response

# Bodycodigo=101&nome=Mesa&quantidade=5&preco=189.90

# request.Post:

#  <QueryDict: {
#     'codigo': ['101'],
#     'nome': ['Mesa'],
#     'quantidade': ['5'],
#     'preco': ['189.90']
#  }>

# Observe que o body não é um JSON. Ele está no formato 
# application/x-www-form-urlencoded, que é o formato padrão 
# de envio de formulários HTML.

# a função render:
# - Localiza o template HTML.
# - Processa o template utilizando o contexto.
# - Instancia um objeto HttpResponse com o HTML produzido.
# - Retorna esse objeto.