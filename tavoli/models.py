from django.db import models


class Tavolo(models.Model):
    STATO_CHOICES = [
        ('libero', 'Libero'),
        ('occupato', 'Occupato'),
        ('prenotato', 'Prenotato'),
        ('non_disponibile', 'Non disponibile'),
    ]

    numero = models.IntegerField(unique=True)
    posti = models.IntegerField(default=4)
    stato = models.CharField(max_length=20, choices=STATO_CHOICES, default='libero')
    note = models.TextField(blank=True)

    class Meta:
        verbose_name = 'Tavolo'
        verbose_name_plural = 'Tavoli'
        ordering = ['numero']

    def __str__(self):
        return f'Tavolo {self.numero}'
