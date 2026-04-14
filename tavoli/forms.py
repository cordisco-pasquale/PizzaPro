from django import forms
from .models import Tavolo


class TavoloForm(forms.ModelForm):
    class Meta:
        model = Tavolo
        fields = ['numero', 'posti', 'stato', 'note']
        widgets = {
            'numero': forms.NumberInput(attrs={'class': 'form-control'}),
            'posti': forms.NumberInput(attrs={'class': 'form-control'}),
            'stato': forms.Select(attrs={'class': 'form-select'}),
            'note': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
        }
        labels = {
            'numero': 'Numero tavolo',
            'posti': 'Posti',
            'stato': 'Stato',
            'note': 'Note',
        }
