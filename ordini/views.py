from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.urls import reverse
from django.utils import timezone

from .models import Ordine, RigaOrdine, RigaOrdineExtra
from menu.models import Prodotto, Categoria, ExtraIngrediente
from tavoli.models import Tavolo


def ordini_lista(request):
    ordini = (
        Ordine.objects
        .filter(stato='aperto')
        .select_related('tavolo')
        .prefetch_related('righe')
    )
    return render(request, 'ordini/ordini_lista.html', {
        'ordini': ordini,
        'sezione_attiva': 'ordini',
    })


def apri_cassa_tavolo(request, tavolo_pk):
    tavolo = get_object_or_404(Tavolo, pk=tavolo_pk)
    ordine = Ordine.objects.filter(tavolo=tavolo, stato='aperto').first()
    if not ordine:
        ordine = Ordine.objects.create(tipo='tavolo', tavolo=tavolo)
        tavolo.stato = 'occupato'
        tavolo.save()
    return redirect('ordini:cassa', ordine_pk=ordine.pk)


def apri_cassa_banco(request):
    if request.method == 'POST':
        tipo = request.POST.get('tipo', 'banco')
        if tipo not in ('banco', 'asporto'):
            tipo = 'banco'
        ordine = Ordine.objects.create(tipo=tipo)
        return redirect('ordini:cassa', ordine_pk=ordine.pk)
    return redirect('ordini:ordini_lista')


def cassa(request, ordine_pk):
    ordine = get_object_or_404(Ordine, pk=ordine_pk)
    categorie = Categoria.objects.all()
    cat_id = request.GET.get('cat')

    if cat_id:
        try:
            categoria_attiva = Categoria.objects.get(pk=cat_id)
            prodotti = Prodotto.objects.filter(categoria=categoria_attiva, attivo=True)
        except Categoria.DoesNotExist:
            categoria_attiva = None
            prodotti = Prodotto.objects.filter(attivo=True)
    else:
        categoria_attiva = None
        prodotti = Prodotto.objects.filter(attivo=True)

    righe = ordine.righe.select_related('prodotto').prefetch_related('extras__extra__ingrediente').all()
    extras_disponibili = ExtraIngrediente.objects.filter(attivo=True).select_related('ingrediente')

    return render(request, 'ordini/cassa.html', {
        'ordine': ordine,
        'categorie': categorie,
        'prodotti': prodotti,
        'categoria_attiva': categoria_attiva,
        'cat_id': cat_id or '',
        'righe': righe,
        'extras_disponibili': extras_disponibili,
        'sezione_attiva': 'ordini',
    })


def aggiungi_prodotto(request, ordine_pk):
    if request.method != 'POST':
        return redirect('ordini:cassa', ordine_pk=ordine_pk)

    ordine = get_object_or_404(Ordine, pk=ordine_pk, stato='aperto')
    prodotto_id = request.POST.get('prodotto_id')
    extra_ids = request.POST.getlist('extra_ids')
    cat_id = request.POST.get('cat_id', '')

    prodotto = get_object_or_404(Prodotto, pk=prodotto_id, attivo=True)

    if not extra_ids:
        riga = RigaOrdine.objects.filter(
            ordine=ordine, prodotto=prodotto
        ).filter(extras__isnull=True).first()
        if riga:
            riga.quantita += 1
            riga.save()
            # Se l'ordine era già stato inviato, rimandarlo in preparazione
            if ordine.stato_kds == 'pronto':
                ordine.stato_kds = 'in_preparazione'
                ordine.save()
            url = reverse('ordini:cassa', args=[ordine_pk])
            if cat_id:
                url += f'?cat={cat_id}'
            return redirect(url)

    riga = RigaOrdine.objects.create(
        ordine=ordine,
        prodotto=prodotto,
        prezzo_unitario=prodotto.prezzo_base,
        quantita=1,
    )

    if extra_ids:
        extras = ExtraIngrediente.objects.filter(pk__in=extra_ids, attivo=True)
        for extra in extras:
            RigaOrdineExtra.objects.create(
                riga=riga,
                extra=extra,
                prezzo_al_momento=extra.prezzo_extra,
            )

    # Se l'ordine era già stato inviato, rimandarlo in preparazione
    if ordine.stato_kds == 'pronto':
        ordine.stato_kds = 'in_preparazione'
        ordine.save()

    url = reverse('ordini:cassa', args=[ordine_pk])
    if cat_id:
        url += f'?cat={cat_id}'
    return redirect(url)


def incrementa_riga(request, ordine_pk, riga_pk):
    if request.method == 'POST':
        riga = get_object_or_404(RigaOrdine, pk=riga_pk, ordine_id=ordine_pk)
        riga.quantita += 1
        riga.save()
    cat_id = request.POST.get('cat_id', '')
    url = reverse('ordini:cassa', args=[ordine_pk])
    if cat_id:
        url += f'?cat={cat_id}'
    return redirect(url)


def decrementa_riga(request, ordine_pk, riga_pk):
    if request.method == 'POST':
        riga = get_object_or_404(RigaOrdine, pk=riga_pk, ordine_id=ordine_pk)
        if riga.quantita > 1:
            riga.quantita -= 1
            riga.save()
        else:
            riga.delete()
    cat_id = request.POST.get('cat_id', '')
    url = reverse('ordini:cassa', args=[ordine_pk])
    if cat_id:
        url += f'?cat={cat_id}'
    return redirect(url)


def elimina_riga(request, ordine_pk, riga_pk):
    if request.method == 'POST':
        riga = get_object_or_404(RigaOrdine, pk=riga_pk, ordine_id=ordine_pk)
        riga.delete()
    cat_id = request.POST.get('cat_id', '')
    url = reverse('ordini:cassa', args=[ordine_pk])
    if cat_id:
        url += f'?cat={cat_id}'
    return redirect(url)


def invia_ordine(request, ordine_pk):
    """Invia l'ordine alla cucina (KDS) senza chiuderlo."""
    if request.method == 'POST':
        ordine = get_object_or_404(Ordine, pk=ordine_pk, stato='aperto')
        if not ordine.righe.exists():
            messages.warning(request, 'Aggiungi almeno un prodotto prima di inviare.')
            return redirect('ordini:cassa', ordine_pk=ordine_pk)
        ordine.stato_kds = 'in_preparazione'
        ordine.save()
        messages.success(request, f'Ordine inviato in cucina.')
    return redirect('ordini:ordini_lista')


def chiudi_ordine(request, ordine_pk):
    if request.method == 'POST':
        ordine = get_object_or_404(Ordine, pk=ordine_pk, stato='aperto')
        ordine.stato = 'completato'
        ordine.save()
        if ordine.tavolo:
            ordine.tavolo.stato = 'libero'
            ordine.tavolo.save()
        messages.success(request, f'Ordine #{ordine.pk} chiuso. Totale: € {ordine.totale:.2f}')
    return redirect('ordini:ordini_lista')


def annulla_ordine(request, ordine_pk):
    if request.method == 'POST':
        ordine = get_object_or_404(Ordine, pk=ordine_pk, stato='aperto')
        ordine.stato = 'annullato'
        ordine.save()
        if ordine.tavolo:
            ordine.tavolo.stato = 'libero'
            ordine.tavolo.save()
        messages.warning(request, f'Ordine #{ordine.pk} annullato.')
    return redirect('ordini:ordini_lista')


# ── KDS ──────────────────────────────────────────────────────

def kds(request):
    ordini_attivi = (
        Ordine.objects
        .filter(stato='aperto', stato_kds__in=['in_preparazione', 'pronto'])
        .select_related('tavolo')
        .prefetch_related(
            'righe__prodotto',
            'righe__extras__extra__ingrediente',
        )
        .order_by('creato_il')
    )

    # Filtra solo ordini che hanno almeno una riga da mandare in KDS
    ordini_con_kds = [
        o for o in ordini_attivi
        if any(r.prodotto.send_to_kds for r in o.righe.all())
    ]

    ordini_tavolo = [o for o in ordini_con_kds if o.tipo == 'tavolo']
    ordini_banco  = [o for o in ordini_con_kds if o.tipo in ('banco', 'asporto')]

    return render(request, 'ordini/kds.html', {
        'ordini_tavolo': ordini_tavolo,
        'ordini_banco': ordini_banco,
    })


def kds_pronto(request, ordine_pk):
    if request.method == 'POST':
        ordine = get_object_or_404(Ordine, pk=ordine_pk)
        ordine.stato_kds = 'pronto'
        ordine.save()
    return redirect('ordini:kds')


def kds_ripristina(request, ordine_pk):
    """Rimanda un ordine 'pronto' in preparazione (es. errore)."""
    if request.method == 'POST':
        ordine = get_object_or_404(Ordine, pk=ordine_pk)
        ordine.stato_kds = 'in_preparazione'
        ordine.save()
    return redirect('ordini:kds')
