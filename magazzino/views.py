from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import Ingrediente, Categoria
from .forms import IngredienteForm, CategoriaForm, CaricoForm, ScaricoForm


# ───────────────────────── DASHBOARD PRINCIPALE ─────────────────────────

def dashboard(request):
    ingredienti_attivi = Ingrediente.objects.filter(attivo=True)
    sotto_scorta_list = [i for i in ingredienti_attivi if i.sotto_livello_minimo]

    context = {
        'totale_ingredienti': ingredienti_attivi.count(),
        'sotto_scorta_count': len(sotto_scorta_list),
        'sotto_scorta_list': sotto_scorta_list[:5],
        'ultimi_ingredienti': ingredienti_attivi.order_by('-id')[:5],
        'sezione_attiva': 'dashboard',
    }
    return render(request, 'dashboard.html', context)


# ───────────────────────── INGREDIENTI ─────────────────────────

def ingredienti_lista(request):
    q = request.GET.get('q', '')
    solo_sotto_scorta = request.GET.get('sotto_scorta', '')

    ingredienti = Ingrediente.objects.filter(attivo=True)
    if q:
        ingredienti = ingredienti.filter(nome__icontains=q)

    ingredienti = list(ingredienti)
    if solo_sotto_scorta:
        ingredienti = [i for i in ingredienti if i.sotto_livello_minimo]

    context = {
        'ingredienti': ingredienti,
        'q': q,
        'solo_sotto_scorta': solo_sotto_scorta,
        'sezione_attiva': 'magazzino',
    }
    return render(request, 'magazzino/ingredienti_lista.html', context)


def ingrediente_aggiungi(request):
    if request.method == 'POST':
        form = IngredienteForm(request.POST)
        if form.is_valid():
            ingrediente = form.save()
            messages.success(request, f'Ingrediente "{ingrediente.nome}" aggiunto con successo.')
            return redirect('magazzino:ingredienti_lista')
    else:
        form = IngredienteForm()

    return render(request, 'magazzino/ingrediente_form.html', {
        'form': form,
        'titolo': 'Aggiungi Ingrediente',
        'sezione_attiva': 'magazzino',
    })


def ingrediente_modifica(request, pk):
    ingrediente = get_object_or_404(Ingrediente, pk=pk)
    if request.method == 'POST':
        form = IngredienteForm(request.POST, instance=ingrediente)
        if form.is_valid():
            form.save()
            messages.success(request, f'Ingrediente "{ingrediente.nome}" aggiornato.')
            return redirect('magazzino:ingredienti_lista')
    else:
        form = IngredienteForm(instance=ingrediente)

    return render(request, 'magazzino/ingrediente_form.html', {
        'form': form,
        'ingrediente': ingrediente,
        'titolo': f'Modifica: {ingrediente.nome}',
        'sezione_attiva': 'magazzino',
    })


def ingrediente_elimina(request, pk):
    ingrediente = get_object_or_404(Ingrediente, pk=pk)
    if request.method == 'POST':
        nome = ingrediente.nome
        ingrediente.attivo = False
        ingrediente.save()
        messages.success(request, f'Ingrediente "{nome}" disattivato.')
        return redirect('magazzino:ingredienti_lista')

    return render(request, 'magazzino/ingrediente_elimina.html', {
        'ingrediente': ingrediente,
        'sezione_attiva': 'magazzino',
    })


# ───────────────────────── CARICO / SCARICO ─────────────────────────

def carico_magazzino(request, pk):
    ingrediente = get_object_or_404(Ingrediente, pk=pk)
    if request.method == 'POST':
        form = CaricoForm(request.POST)
        if form.is_valid():
            qty = form.cleaned_data['quantita']
            ingrediente.quantita_disponibile += qty
            ingrediente.save()
            messages.success(
                request,
                f'Caricati {qty} {ingrediente.unita_misura} di "{ingrediente.nome}". '
                f'Totale: {ingrediente.quantita_disponibile} {ingrediente.unita_misura}.'
            )
            return redirect('magazzino:ingredienti_lista')
    else:
        form = CaricoForm()

    return render(request, 'magazzino/carico_form.html', {
        'form': form,
        'ingrediente': ingrediente,
        'sezione_attiva': 'magazzino',
    })


def scarico_magazzino(request, pk):
    ingrediente = get_object_or_404(Ingrediente, pk=pk)
    if request.method == 'POST':
        form = ScaricoForm(request.POST, max_quantita=ingrediente.quantita_disponibile)
        if form.is_valid():
            qty = form.cleaned_data['quantita']
            if qty > ingrediente.quantita_disponibile:
                form.add_error('quantita', 'Quantità superiore allo stock disponibile.')
            else:
                ingrediente.quantita_disponibile -= qty
                ingrediente.save()
                messages.success(
                    request,
                    f'Scaricati {qty} {ingrediente.unita_misura} di "{ingrediente.nome}". '
                    f'Rimanente: {ingrediente.quantita_disponibile} {ingrediente.unita_misura}.'
                )
                return redirect('magazzino:ingredienti_lista')
    else:
        form = ScaricoForm(max_quantita=ingrediente.quantita_disponibile)

    return render(request, 'magazzino/scarico_form.html', {
        'form': form,
        'ingrediente': ingrediente,
        'sezione_attiva': 'magazzino',
    })
