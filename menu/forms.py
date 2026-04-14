from django import forms
from .models import Prodotto, ExtraIngrediente, Categoria


class CategoriaForm(forms.ModelForm):
    class Meta:
        model = Categoria
        fields = ['nome', 'ordine', 'icona']
        widgets = {
            'nome': forms.TextInput(attrs={'class': 'form-control'}),
            'ordine': forms.NumberInput(attrs={'class': 'form-control'}),
            'icona': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'es. bi-grid'}),
        }


class ProdottoForm(forms.ModelForm):
    class Meta:
        model = Prodotto
        fields = ['nome', 'categoria', 'descrizione', 'prezzo_base', 'send_to_kds', 'stato', 'ordine', 'attivo']
        widgets = {
            'nome': forms.TextInput(attrs={'class': 'form-control'}),
            'categoria': forms.Select(attrs={'class': 'form-select'}),
            'descrizione': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
            'prezzo_base': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'stato': forms.Select(attrs={'class': 'form-select'}),
            'ordine': forms.NumberInput(attrs={'class': 'form-control'}),
        }


class ExtraIngredienteForm(forms.ModelForm):
    class Meta:
        model = ExtraIngrediente
        fields = ['ingrediente', 'prezzo_extra', 'attivo']
        widgets = {
            'ingrediente': forms.Select(attrs={'class': 'form-select'}),
            'prezzo_extra': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
        }
