from django.db.models.signals import post_save
from django.dispatch import receiver
from patients.models import Patient
from .models import DossierMedical

@receiver(post_save, sender=Patient)
def create_dossier_medical(sender, instance, created, **kwargs):
    if created:
        DossierMedical.objects.create(patient=instance)
