from django.db import models
from patients.models import Patient
from personnel.models import Personnel
from django.utils import timezone

class DossierMedical(models.Model):
    patient = models.OneToOneField(Patient, on_delete=models.CASCADE)
    traitements_en_cours = models.TextField(blank=True)

    def __str__(self):
        return f"Dossier médical de {self.patient}"

class DocumentMedical(models.Model):
    TYPE_CHOICES = [
        ("analyse", "Analyse de laboratoire"),
        ("radio", "Examen radiologique"),
        ("ordonnance", "Ordonnance médicale"),
        ("compte_rendu", "Compte rendu d'hospitalisation"),
        ("certificat", "Certificat médical"),
        ("autre", "Autre")
    ]
    dossier = models.ForeignKey(DossierMedical, on_delete=models.CASCADE, related_name="documents")
    type_document = models.CharField(max_length=30, choices=TYPE_CHOICES)
    fichier = models.FileField(upload_to='documents/')
    date_ajout = models.DateTimeField(default=timezone.now)
    ajoute_par = models.ForeignKey(Personnel, on_delete=models.SET_NULL, null=True)
    commentaire = models.CharField(max_length=255, blank=True)

    def __str__(self):
        return f"{self.get_type_document_display()} - {self.dossier.patient} ({self.date_ajout:%d/%m/%Y})"

class Traitement(models.Model):
    dossier = models.ForeignKey(DossierMedical, on_delete=models.CASCADE, related_name="traitements")
    date_debut = models.DateField(default=timezone.now)
    date_fin = models.DateField(blank=True, null=True)
    medicament = models.CharField(max_length=255)
    posologie = models.CharField(max_length=255)
    observations = models.TextField(blank=True)
    ajoute_par = models.ForeignKey(Personnel, on_delete=models.SET_NULL, null=True)
    date_ajout = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"{self.medicament} ({self.date_debut:%d/%m/%Y})"

class JournalAccesDossier(models.Model):
    dossier = models.ForeignKey(DossierMedical, on_delete=models.CASCADE)
    utilisateur = models.ForeignKey('auth.User', on_delete=models.SET_NULL, null=True)
    action = models.CharField(max_length=50)  # consultation, modification, ajout_document, etc.
    date = models.DateTimeField(default=timezone.now)
    details = models.CharField(max_length=255, blank=True)

    def __str__(self):
        return f"{self.utilisateur} - {self.action} - {self.date:%d/%m/%Y %H:%M}"
