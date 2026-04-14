from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import Prodotto, ExtraIngrediente, Categoria
from .forms import ProdottoForm, ExtraIngredienteForm, CategoriaForm


# ───────────────────────── PRODOTTI ─────────────────────────

def prodotti_lista(request):
    q = request.GET.get('q', '')
    categoria_id = request.GET.get('categoria', '')

    prodotti = Prodotto.objects.filter(attivo=True).select_related('categoria')
    if q:
        prodotti = prodotti.filter(nome__icontains=q)
    if categoria_id:
        prodotti = prodotti.filter(categoria_id=categoria_id)

    categorie = Categoria.objects.all()

    return render(request, 'menu/prodotti_lista.html', {
        'prodotti': prodotti,
        'categorie': categorie,
        'q': q,
        'categoria_id': categoria_id,
        'sezione_attiva': 'menu',
    })


def prodotto_aggiungi(request):
    if request.method == 'POST':
        form = ProdottoForm(request.POST)
        if form.is_valid():
            prodotto = form.save()
            messages.success(request, f'Prodotto "{prodotto.nome}" aggiunto.')
            return redirect('menu:prodotti_lista')
    else:
        form = ProdottoForm()

    return render(request, 'menu/prodotto_form.html', {
        'form': form,
        'titolo': 'Aggiungi Prodotto',
        'sezione_attiva': 'menu',
    })


def prodotto_modifica(request, pk):
    prodotto = get_object_or_404(Prodotto, pk=pk)
    if request.method == 'POST':
        form = ProdottoForm(request.POST, instance=prodotto)
        if form.is_valid():
            form.save()
            messages.success(request, f'Prodotto "{prodotto.nome}" aggiornato.')
            return redirect('menu:prodotti_lista')
    else:
        form = ProdottoForm(instance=prodotto)

    return render(request, 'menu/prodotto_form.html', {
        'form': form,
        'prodotto': prodotto,
        'titolo': f'Modifica: {prodotto.nome}',
        'sezione_attiva': 'menu',
    })


def prodotto_elimina(request, pk):
    prodotto = get_object_or_404(Prodotto, pk=pk)
    if request.method == 'POST':
        nome = prodotto.nome
        prodotto.attivo = False
        prodotto.save()
        messages.success(request, f'Prodotto "{nome}" disattivato.')
        return redirect('menu:prodotti_lista')

    return render(request, 'menu/prodotto_elimina.html', {
        'prodotto': prodotto,
        'sezione_attiva': 'menu',
    })


# ───────────────────────── EXTRA INGREDIENTI ─────────────────────────

def extra_lista(request):
    extras = ExtraIngrediente.objects.select_related('ingrediente').all()
    return render(request, 'menu/extra_lista.html', {
        'extras': extras,
        'sezione_attiva': 'menu_extra',
    })


def extra_aggiungi(request):
    if request.method == 'POST':
        form = ExtraIngredienteForm(request.POST)
        if form.is_valid():
            extra = form.save()
            messages.success(request, f'"{extra.nome}" aggiunto agli extra.')
            return redirect('menu:extra_lista')
    else:
        form = ExtraIngredienteForm()

    return render(request, 'menu/extra_form.html', {
        'form': form,
        'titolo': 'Aggiungi extra',
        'sezione_attiva': 'menu_extra',
    })


def extra_modifica(request, pk):
    extra = get_object_or_404(ExtraIngrediente, pk=pk)
    if request.method == 'POST':
        form = ExtraIngredienteForm(request.POST, instance=extra)
        if form.is_valid():
            form.save()
            messages.success(request, f'"{extra.nome}" aggiornato.')
            return redirect('menu:extra_lista')
    else:
        form = ExtraIngredienteForm(instance=extra)

    return render(request, 'menu/extra_form.html', {
        'form': form,
        'extra': extra,
        'titolo': f'Modifica: {extra.nome}',
        'sezione_attiva': 'menu_extra',
    })


def extra_elimina(request, pk):
    extra = get_object_or_404(ExtraIngrediente, pk=pk)
    if request.method == 'POST':
        nome = extra.nome
        extra.delete()
        messages.success(request, f'"{nome}" rimosso dagli extra.')
        return redirect('menu:extra_lista')

    return render(request, 'menu/extra_elimina.html', {
        'extra': extra,
        'sezione_attiva': 'menu_extra',
    })


# ───────────────────────── CATEGORIE ─────────────────────────

def categorie_lista(request):
    categorie = Categoria.objects.all()
    return render(request, 'menu/categorie_lista.html', {
        'categorie': categorie,
        'sezione_attiva': 'menu_categorie',
    })


def categoria_aggiungi(request):
    if request.method == 'POST':
        form = CategoriaForm(request.POST)
        if form.is_valid():
            categoria = form.save()
            messages.success(request, f'Categoria "{categoria.nome}" aggiunta.')
            return redirect('menu:categorie_lista')
    else:
        form = CategoriaForm()

    return render(request, 'menu/categoria_form.html', {
        'form': form,
        'titolo': 'Aggiungi Categoria',
        'sezione_attiva': 'menu_categorie',
    })


def categoria_modifica(request, pk):
    categoria = get_object_or_404(Categoria, pk=pk)
    if request.method == 'POST':
        form = CategoriaForm(request.POST, instance=categoria)
        if form.is_valid():
            form.save()
            messages.success(request, f'Categoria "{categoria.nome}" aggiornata.')
            return redirect('menu:categorie_lista')
    else:
        form = CategoriaForm(instance=categoria)

    return render(request, 'menu/categoria_form.html', {
        'form': form,
        'categoria': categoria,
        'titolo': f'Modifica: {categoria.nome}',
        'sezione_attiva': 'menu_categorie',
    })


def categoria_elimina(request, pk):
    categoria = get_object_or_404(Categoria, pk=pk)
    if request.method == 'POST':
        nome = categoria.nome
        categoria.delete()
        messages.success(request, f'Categoria "{nome}" eliminata.')
        return redirect('menu:categorie_lista')

    return render(request, 'menu/categoria_elimina.html', {
        'categoria': categoria,
        'sezione_attiva': 'menu_categorie',
    })
