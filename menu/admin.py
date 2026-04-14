from django.contrib import admin
from .models import Categoria, Prodotto, ExtraIngrediente


@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ['nome', 'ordine', 'icona']
    ordering = ['ordine', 'nome']


@admin.register(Prodotto)
class ProdottoAdmin(admin.ModelAdmin):
    list_display = ['nome', 'categoria', 'prezzo_base', 'stato', 'send_to_kds', 'attivo']
    list_filter = ['categoria', 'stato', 'send_to_kds', 'attivo']
    search_fields = ['nome']


@admin.register(ExtraIngrediente)
class ExtraIngredienteAdmin(admin.ModelAdmin):
    list_display = ['nome_ingrediente', 'prezzo_extra', 'attivo']
    list_filter = ['attivo']
    list_editable = ['prezzo_extra', 'attivo']

    def nome_ingrediente(self, obj):
        return obj.ingrediente.nome
    nome_ingrediente.short_description = 'Ingrediente'
