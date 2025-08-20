from django.db import models
from patients.models import Patient
from personnel.models import Personnel

class RendezVous(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    medecin = models.ForeignKey(Personnel, on_delete=models.SET_NULL, null=True, blank=True, limit_choices_to={"role": "medecin"})
    date_heure = models.DateTimeField()
    statut = models.CharField(max_length=20, choices=[('en_attente', 'En attente'), ('confirme', 'Confirmé'), ('annule', 'Annulé')], default='en_attente')
    motif = models.CharField(max_length=255, blank=True)

    def __str__(self):
        return f"RDV {self.patient} avec {self.medecin or 'à attribuer'} le {self.date_heure:%d/%m/%Y %H:%M}"
