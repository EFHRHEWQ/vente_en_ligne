from django import forms
from .models import Consultation, TypeConsultation

class ConsultationForm(forms.ModelForm):
    class Meta:
        model = Consultation
        fields = ['patient', 'medecin', 'type_consultation', 'symptomes', 'diagnostic', 'prescription']
