from django.contrib import admin
from .models import Facture, Paiement
from clinique.admin import PremiumAdmin

@admin.register(Facture)
class FactureAdmin(PremiumAdmin):
    list_display = ("patient", "consultation", "montant", "date_emission", "payee", "mode_paiement", "echeancier", "montant_restant", "assurance_part", "patient_part")

@admin.register(Paiement)
class PaiementAdmin(PremiumAdmin):
    list_display = ("facture", "date_paiement", "montant", "mode", "reference")
