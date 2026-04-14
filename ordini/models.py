from django.db import models
from django.utils import timezone


class Ordine(models.Model):
    TIPO_CHOICES = [
        ('tavolo', 'Tavolo'),
        ('banco', 'Banco'),
        ('asporto', 'Asporto'),
    ]
    STATO_CHOICES = [
        ('aperto', 'Aperto'),
        ('completato', 'Completato'),
        ('annullato', 'Annullato'),
    ]

    tipo = models.CharField(max_length=10, choices=TIPO_CHOICES)
    tavolo = models.ForeignKey(
        'tavoli.Tavolo', null=True, blank=True,
        on_delete=models.SET_NULL, related_name='ordini'
    )
    STATO_KDS_CHOICES = [
        ('attesa', 'In attesa'),
        ('in_preparazione', 'In preparazione'),
        ('pronto', 'Pronto'),
    ]

    stato = models.CharField(max_length=15, choices=STATO_CHOICES, default='aperto')
    stato_kds = models.CharField(max_length=20, choices=STATO_KDS_CHOICES, default='attesa')
    creato_il = models.DateTimeField(default=timezone.now)
    note = models.TextField(blank=True)

    class Meta:
        verbose_name = 'Ordine'
        verbose_name_plural = 'Ordini'
        ordering = ['-creato_il']

    def __str__(self):
        if self.tipo == 'tavolo' and self.tavolo:
            return f'Ordine Tavolo {self.tavolo.numero} — {self.creato_il:%d/%m %H:%M}'
        return f'Ordine {self.get_tipo_display()} — {self.creato_il:%d/%m %H:%M}'

    @property
    def totale(self):
        return sum(r.subtotale for r in self.righe.all())

    @property
    def num_pezzi(self):
        return sum(r.quantita for r in self.righe.all())


class RigaOrdine(models.Model):
    ordine = models.ForeignKey(Ordine, on_delete=models.CASCADE, related_name='righe')
    prodotto = models.ForeignKey('menu.Prodotto', on_delete=models.CASCADE)
    quantita = models.PositiveIntegerField(default=1)
    prezzo_unitario = models.DecimalField(max_digits=8, decimal_places=2)
    note = models.TextField(blank=True)

    class Meta:
        verbose_name = 'Riga ordine'
        verbose_name_plural = 'Righe ordine'
        ordering = ['id']

    def __str__(self):
        return f'{self.quantita}x {self.prodotto.nome}'

    @property
    def prezzo_extras_unitario(self):
        return sum(e.prezzo_al_momento for e in self.extras.all())

    @property
    def subtotale(self):
        return (self.prezzo_unitario + self.prezzo_extras_unitario) * self.quantita


class RigaOrdineExtra(models.Model):
    riga = models.ForeignKey(RigaOrdine, on_delete=models.CASCADE, related_name='extras')
    extra = models.ForeignKey('menu.ExtraIngrediente', on_delete=models.CASCADE)
    prezzo_al_momento = models.DecimalField(max_digits=6, decimal_places=2)

    class Meta:
        verbose_name = 'Extra riga ordine'
        verbose_name_plural = 'Extra righe ordine'

    def __str__(self):
        return f'+{self.extra.nome}'

    @property
    def nome(self):
        return self.extra.nome
