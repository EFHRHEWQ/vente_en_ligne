from django.db import models
from patients.models import Patient
from personnel.models import Personnel

class TypeConsultation(models.Model):
    nom = models.CharField(max_length=100, unique=True)
    tarif = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.nom} ({self.tarif} FCFA)"

class Consultation(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    medecin = models.ForeignKey(Personnel, on_delete=models.SET_NULL, null=True, limit_choices_to={"role": "medecin"})
    type_consultation = models.ForeignKey(TypeConsultation, on_delete=models.SET_NULL, null=True, blank=True)
    date = models.DateTimeField(auto_now_add=True)
    symptomes = models.TextField()
    diagnostic = models.TextField()
    prescription = models.TextField(blank=True)

    def __str__(self):
        return f"Consultation de {self.patient} par {self.medecin} le {self.date:%d/%m/%Y}"
