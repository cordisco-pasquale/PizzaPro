from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import Tavolo
from .forms import TavoloForm


def tavoli_lista(request):
    tavoli = Tavolo.objects.all()
    totale = tavoli.count()
    liberi = tavoli.filter(stato='libero').count()
    occupati = tavoli.filter(stato='occupato').count()
    prenotati = tavoli.filter(stato='prenotato').count()
    non_disponibili = tavoli.filter(stato='non_disponibile').count()

    return render(request, 'tavoli/tavoli_lista.html', {
        'tavoli': tavoli,
        'totale': totale,
        'liberi': liberi,
        'occupati': occupati,
        'prenotati': prenotati,
        'non_disponibili': non_disponibili,
        'sezione_attiva': 'tavoli',
    })


def tavolo_aggiungi(request):
    if request.method == 'POST':
        form = TavoloForm(request.POST)
        if form.is_valid():
            tavolo = form.save()
            messages.success(request, f'Tavolo {tavolo.numero} aggiunto.')
            return redirect('tavoli:tavoli_lista')
    else:
        form = TavoloForm()

    return render(request, 'tavoli/tavolo_form.html', {
        'form': form,
        'titolo': 'Aggiungi Tavolo',
        'sezione_attiva': 'tavoli',
    })


def tavolo_modifica(request, pk):
    tavolo = get_object_or_404(Tavolo, pk=pk)
    if request.method == 'POST':
        form = TavoloForm(request.POST, instance=tavolo)
        if form.is_valid():
            form.save()
            messages.success(request, f'Tavolo {tavolo.numero} aggiornato.')
            return redirect('tavoli:tavoli_lista')
    else:
        form = TavoloForm(instance=tavolo)

    return render(request, 'tavoli/tavolo_form.html', {
        'form': form,
        'tavolo': tavolo,
        'titolo': f'Modifica Tavolo {tavolo.numero}',
        'sezione_attiva': 'tavoli',
    })


def tavolo_elimina(request, pk):
    tavolo = get_object_or_404(Tavolo, pk=pk)
    if request.method == 'POST':
        numero = tavolo.numero
        tavolo.delete()
        messages.success(request, f'Tavolo {numero} eliminato.')
        return redirect('tavoli:tavoli_lista')

    return render(request, 'tavoli/tavolo_elimina.html', {
        'tavolo': tavolo,
        'sezione_attiva': 'tavoli',
    })


def tavolo_stato(request, pk):
    """Aggiornamento rapido dello stato tramite POST."""
    tavolo = get_object_or_404(Tavolo, pk=pk)
    if request.method == 'POST':
        nuovo_stato = request.POST.get('stato')
        if nuovo_stato in dict(Tavolo.STATO_CHOICES):
            tavolo.stato = nuovo_stato
            tavolo.save()
    return redirect('tavoli:tavoli_lista')
