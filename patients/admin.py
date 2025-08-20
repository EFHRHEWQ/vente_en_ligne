from django.contrib import admin
from .models import Patient
from clinique.admin import PremiumAdmin

@admin.register(Patient)
class PatientAdmin(PremiumAdmin):
    list_display = ("nom", "prenom", "date_naissance", "adresse", "contact", "code_unique", "date_inscription")
