from django.contrib import admin
from .models import Personnel
from clinique.admin import PremiumAdmin

@admin.register(Personnel)
class PersonnelAdmin(PremiumAdmin):
    list_display = ("nom", "prenom", "role", "specialite", "contact", "user")
