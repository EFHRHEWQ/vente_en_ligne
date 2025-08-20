from django import forms
from .models import Facture, Paiement

class FactureForm(forms.ModelForm):
    class Meta:
        model = Facture
        fields = ['patient', 'consultation', 'montant', 'payee', 'mode_paiement', 'echeancier', 'assurance_part', 'patient_part', 'montant_restant']

class PaiementForm(forms.ModelForm):
    class Meta:
        model = Paiement
        fields = ['montant', 'mode', 'reference']
