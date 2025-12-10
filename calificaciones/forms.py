from django import forms
from .models import Calificacion

class CalificacionForm(forms.ModelForm):
    class Meta:
        model = Calificacion
        fields = ['estudiante', 'materia', 'nota', 'periodo']

        widgets = {
            'estudiante': forms.Select(attrs={
                'class': 'form-select',
            }),
            'materia': forms.Select(attrs={
                'class': 'form-select',
            }),
            'nota': forms.NumberInput(attrs={
                'class': 'form-control',
                'step': '0.01',   # Permite decimales
                'min': '0',
                'max': '10',
            }),
            'periodo': forms.Select(attrs={
                'class': 'form-select',
            }),
        }
