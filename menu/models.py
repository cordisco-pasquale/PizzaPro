from django.db import models


class Categoria(models.Model):
    nome = models.CharField(max_length=100)
    ordine = models.IntegerField(default=0)
    icona = models.CharField(max_length=50, default='bi-grid')

    class Meta:
        verbose_name = 'Categoria'
        verbose_name_plural = 'Categorie'
        ordering = ['ordine', 'nome']

    def __str__(self):
        return self.nome


class Prodotto(models.Model):
    STATO_CHOICES = [
        ('disponibile', 'Disponibile'),
        ('esaurito', 'Esaurito'),
        ('non_disponibile', 'Non disponibile'),
    ]

    nome = models.CharField(max_length=100)
    categoria = models.ForeignKey(
        Categoria, on_delete=models.SET_NULL, null=True, blank=True, related_name='prodotti'
    )
    descrizione = models.TextField(blank=True)
    prezzo_base = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    send_to_kds = models.BooleanField(default=True)
    stato = models.CharField(max_length=20, choices=STATO_CHOICES, default='disponibile')
    ordine = models.IntegerField(default=0)
    attivo = models.BooleanField(default=True)

    class Meta:
        verbose_name = 'Prodotto'
        verbose_name_plural = 'Prodotti'
        ordering = ['categoria__ordine', 'ordine', 'nome']

    def __str__(self):
        return self.nome


class ExtraIngrediente(models.Model):
    ingrediente = models.OneToOneField(
        'magazzino.Ingrediente', on_delete=models.CASCADE, related_name='extra_menu'
    )
    prezzo_extra = models.DecimalField(max_digits=6, decimal_places=2, default=0)
    attivo = models.BooleanField(default=True)

    class Meta:
        verbose_name = 'Extra ingrediente'
        verbose_name_plural = 'Extra ingredienti'
        ordering = ['ingrediente__nome']

    def __str__(self):
        return f'{self.ingrediente.nome}  (+€ {self.prezzo_extra})'

    @property
    def nome(self):
        return self.ingrediente.nome
