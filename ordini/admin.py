from django.contrib import admin
from .models import Ordine, RigaOrdine, RigaOrdineExtra


class RigaOrdineExtraInline(admin.TabularInline):
    model = RigaOrdineExtra
    extra = 0


class RigaOrdineInline(admin.TabularInline):
    model = RigaOrdine
    extra = 0
    show_change_link = True


@admin.register(Ordine)
class OrdineAdmin(admin.ModelAdmin):
    list_display = ['id', 'tipo', 'tavolo', 'stato', 'num_pezzi', 'totale_display', 'creato_il']
    list_filter = ['tipo', 'stato']
    inlines = [RigaOrdineInline]

    def totale_display(self, obj):
        return f'€ {obj.totale:.2f}'
    totale_display.short_description = 'Totale'


@admin.register(RigaOrdine)
class RigaOrdineAdmin(admin.ModelAdmin):
    list_display = ['ordine', 'prodotto', 'quantita', 'prezzo_unitario']
    inlines = [RigaOrdineExtraInline]
