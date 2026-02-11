from django import forms
from .models import LostPhone

class ReportForm(forms.ModelForm):
    class Meta:
        model = LostPhone
        fields = ["nom", "prenom", "numero", "imei", "email"]
