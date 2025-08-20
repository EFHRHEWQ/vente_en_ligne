from django.contrib import admin
from .models import Consultation, TypeConsultation
from clinique.admin import PremiumAdmin

@admin.register(Consultation)
class ConsultationAdmin(PremiumAdmin):
    list_display = ("patient", "medecin", "type_consultation", "date")

@admin.register(TypeConsultation)
class TypeConsultationAdmin(PremiumAdmin):
    list_display = ("nom", "tarif")
