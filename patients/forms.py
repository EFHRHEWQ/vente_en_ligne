from django import forms
from .models import Patient

class PatientForm(forms.ModelForm):
    class Meta:
        model = Patient
        fields = [
            'nom', 'prenom', 'date_naissance', 'adresse', 'contact', 'antecedents', 'code_unique'
        ]
