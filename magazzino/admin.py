from django.contrib import admin
from .models import Categoria, Ingrediente


@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ('nome', 'ordine', 'icona')
    ordering = ('ordine', 'nome')


@admin.register(Ingrediente)
class IngredienteAdmin(admin.ModelAdmin):
    list_display = ('nome', 'quantita_disponibile', 'unita_misura', 'livello_minimo', 'costo_per_unita', 'attivo', 'sotto_livello_minimo')
    list_filter = ('attivo', 'unita_misura')
    search_fields = ('nome',)
    ordering = ('nome',)
    readonly_fields = ('sotto_livello_minimo', 'percentuale_stock', 'colore_stock')
