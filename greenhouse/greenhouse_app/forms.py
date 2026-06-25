from django import forms
from django.core.exceptions import ValidationError
from .models import Sale, Purchase, Harvest

class SaleForm(forms.ModelForm):
    class Meta:
        model = Sale
        fields = ['date', 'buyer', 'crop', 'quantity_kg', 'price_per_kg']
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date'}),
            'quantity_kg': forms.NumberInput(attrs={'min': 0}),
            'price_per_kg': forms.NumberInput(attrs={'min': 0}),
        }

    def clean_quantity_kg(self):
        qty = self.cleaned_data.get('quantity_kg', 0)
        if qty <= 0:
            raise ValidationError('Количество должно быть больше нуля.')
        return qty

# Аналогичные формы можно создать для Purchase и Harvest, но для отчётов они не обязательны.
