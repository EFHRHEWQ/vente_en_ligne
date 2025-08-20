from django.db import models
from patients.models import Patient
from consultations.models import Consultation

class Facture(models.Model):
    MODES_PAIEMENT = [
        ("especes", "Espèces"),
        ("mobile_money", "Mobile Money"),
        ("carte", "Carte bancaire"),
        ("assurance", "Assurance médicale"),
    ]
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    consultation = models.OneToOneField(Consultation, on_delete=models.CASCADE, null=True, blank=True)
    montant = models.DecimalField(max_digits=10, decimal_places=2)
    date_emission = models.DateTimeField(auto_now_add=True)
    payee = models.BooleanField(default=False)
    mode_paiement = models.CharField(max_length=50, choices=MODES_PAIEMENT, blank=True)
    echeancier = models.BooleanField(default=False)
    montant_restant = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    assurance_part = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    patient_part = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    def __str__(self):
        return f"Facture #{self.id} - {self.patient} - {self.montant}€"

class Paiement(models.Model):
    facture = models.ForeignKey(Facture, on_delete=models.CASCADE, related_name="paiements")
    date_paiement = models.DateTimeField(auto_now_add=True)
    montant = models.DecimalField(max_digits=10, decimal_places=2)
    mode = models.CharField(max_length=50, choices=Facture.MODES_PAIEMENT)
    reference = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return f"Paiement {self.montant}€ - {self.get_mode_display()}"
