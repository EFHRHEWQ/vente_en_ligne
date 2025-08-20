from django.db.models.signals import post_save
from django.dispatch import receiver
from consultations.models import Consultation
from .models import Facture

@receiver(post_save, sender=Consultation)
def create_facture_after_consultation(sender, instance, created, **kwargs):
    if created and not hasattr(instance, 'facture'):
        tarif = 0
        if instance.type_consultation and instance.type_consultation.tarif:
            tarif = instance.type_consultation.tarif
        Facture.objects.create(
            patient=instance.patient,
            consultation=instance,
            montant=tarif,
            montant_restant=tarif
        )
