from django.contrib import admin
from .models import Tavolo


@admin.register(Tavolo)
class TavoloAdmin(admin.ModelAdmin):
    list_display = ('numero', 'posti', 'stato', 'note')
    list_filter = ('stato',)
    list_editable = ('stato',)
    ordering = ('numero',)
