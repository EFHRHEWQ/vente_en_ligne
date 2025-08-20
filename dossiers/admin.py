from django.contrib import admin
from .models import DossierMedical, DocumentMedical, Traitement, JournalAccesDossier
from clinique.admin import PremiumAdmin

@admin.register(DossierMedical)
class DossierMedicalAdmin(PremiumAdmin):
    list_display = ("patient", "traitements_en_cours")

@admin.register(DocumentMedical)
class DocumentMedicalAdmin(PremiumAdmin):
    list_display = ("dossier", "type_document", "date_ajout", "ajoute_par")

@admin.register(Traitement)
class TraitementAdmin(PremiumAdmin):
    list_display = ("dossier", "medicament", "date_debut", "date_fin", "ajoute_par")

@admin.register(JournalAccesDossier)
class JournalAccesDossierAdmin(PremiumAdmin):
    list_display = ("dossier", "utilisateur", "action", "date")
