from django.db import models
from django.utils import timezone

class Patient(models.Model):
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    date_naissance = models.DateField()
    adresse = models.CharField(max_length=255)
    contact = models.CharField(max_length=30)
    antecedents = models.TextField(blank=True)
    code_unique = models.CharField(max_length=20, unique=True)
    date_inscription = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"{self.nom} {self.prenom} ({self.code_unique})"
