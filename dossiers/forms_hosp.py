from django import forms
from .models_hosp import Hospitalisation

class HospitalisationForm(forms.ModelForm):
    class Meta:
        model = Hospitalisation
        fields = ['patient', 'chambre', 'date_admission', 'date_sortie', 'soins', 'medecin_responsable']
