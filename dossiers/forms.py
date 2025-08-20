from django import forms
from .models import DossierMedical, DocumentMedical, Traitement

class DossierMedicalForm(forms.ModelForm):
    class Meta:
        model = DossierMedical
        fields = ['patient', 'traitements_en_cours']

class DocumentMedicalForm(forms.ModelForm):
    class Meta:
        model = DocumentMedical
        fields = ['type_document', 'fichier', 'commentaire']

class TraitementForm(forms.ModelForm):
    class Meta:
        model = Traitement
        fields = ['date_debut', 'date_fin', 'medicament', 'posologie', 'observations']
