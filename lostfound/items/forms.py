from django import forms
from .models import Item


class ItemForm(forms.ModelForm):
    date_event = forms.DateField(required=False, widget=forms.DateInput(attrs={'type': 'date'}))

    class Meta:
        model = Item
        fields = ['title', 'description', 'image', 'location', 'date_event', 'kind']
