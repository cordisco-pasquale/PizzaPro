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


class Ingrediente(models.Model):
    UNITA_CHOICES = [
        ('kg', 'Kg'),
        ('g', 'Grammi'),
        ('litri', 'Litri'),
        ('ml', 'Millilitri'),
        ('pezzi', 'Pezzi'),
    ]

    nome = models.CharField(max_length=100)
    quantita_disponibile = models.DecimalField(max_digits=10, decimal_places=3, default=0)
    unita_misura = models.CharField(max_length=10, choices=UNITA_CHOICES, default='kg')
    livello_minimo = models.DecimalField(max_digits=10, decimal_places=3, default=0)
    costo_per_unita = models.DecimalField(max_digits=10, decimal_places=4, default=0)
    attivo = models.BooleanField(default=True)

    class Meta:
        verbose_name = 'Ingrediente'
        verbose_name_plural = 'Ingredienti'
        ordering = ['nome']

    def __str__(self):
        return f"{self.nome} ({self.quantita_disponibile} {self.unita_misura})"

    @property
    def sotto_livello_minimo(self):
        return self.quantita_disponibile <= self.livello_minimo

    @property
    def percentuale_stock(self):
        if self.livello_minimo <= 0:
            return 100
        pct = float(self.quantita_disponibile / self.livello_minimo) * 50
        return min(int(pct), 100)

    @property
    def colore_stock(self):
        if self.sotto_livello_minimo:
            return 'danger'
        if self.percentuale_stock < 80:
            return 'warning'
        return 'success'