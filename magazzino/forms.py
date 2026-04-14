from django import forms
from .models import Ingrediente, Categoria


class CategoriaForm(forms.ModelForm):
    class Meta:
        model = Categoria
        fields = ['nome', 'ordine', 'icona']
        widgets = {
            'nome': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nome categoria'}),
            'ordine': forms.NumberInput(attrs={'class': 'form-control'}),
            'icona': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'es. bi-box'}),
        }


class IngredienteForm(forms.ModelForm):
    class Meta:
        model = Ingrediente
        fields = ['nome', 'unita_misura', 'quantita_disponibile', 'livello_minimo', 'costo_per_unita', 'attivo']
        widgets = {
            'nome': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nome ingrediente'}),
            'unita_misura': forms.Select(attrs={'class': 'form-select'}),
            'quantita_disponibile': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.001'}),
            'livello_minimo': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.001'}),
            'costo_per_unita': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.0001'}),
            'attivo': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }
        labels = {
            'nome': 'Nome',
            'unita_misura': 'Unità di misura',
            'quantita_disponibile': 'Quantità disponibile',
            'livello_minimo': 'Livello minimo scorta',
            'costo_per_unita': 'Costo per unità (€)',
            'attivo': 'Attivo',
        }


class CaricoForm(forms.Form):
    quantita = forms.DecimalField(
        max_digits=10, decimal_places=3, min_value=0.001,
        label='Quantità da caricare',
        widget=forms.NumberInput(attrs={'class': 'form-control', 'step': '0.001', 'placeholder': '0.000'})
    )
    note = forms.CharField(
        required=False, max_length=255,
        label='Note',
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Fornitore, numero DDT, ecc.'})
    )


class ScaricoForm(forms.Form):
    quantita = forms.DecimalField(
        max_digits=10, decimal_places=3, min_value=0.001,
        label='Quantità da scaricare',
        widget=forms.NumberInput(attrs={'class': 'form-control', 'step': '0.001', 'placeholder': '0.000'})
    )
    note = forms.CharField(
        required=False, max_length=255,
        label='Note',
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Motivo scarico'})
    )

    def __init__(self, *args, max_quantita=None, **kwargs):
        super().__init__(*args, **kwargs)
        if max_quantita is not None:
            self.fields['quantita'].max_value = max_quantita
            self.fields['quantita'].widget.attrs['max'] = str(max_quantita)
