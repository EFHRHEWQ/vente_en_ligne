from django.db import models
from patients.models import Patient
from personnel.models import Personnel

class Chambre(models.Model):
    numero = models.CharField(max_length=10, unique=True)
    lit = models.CharField(max_length=10)

    def __str__(self):
        return f"Chambre {self.numero} - Lit {self.lit}"

class Hospitalisation(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    chambre = models.ForeignKey(Chambre, on_delete=models.SET_NULL, null=True)
    date_admission = models.DateField()
    date_sortie = models.DateField(blank=True, null=True)
    soins = models.TextField(blank=True)
    medecin_responsable = models.ForeignKey(Personnel, on_delete=models.SET_NULL, null=True, limit_choices_to={"role": "medecin"})

    def __str__(self):
        return f"Hospitalisation de {self.patient} en {self.chambre} du {self.date_admission}"
