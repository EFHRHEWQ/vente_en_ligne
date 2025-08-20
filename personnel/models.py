from django.db import models
from django.contrib.auth.models import User

class Personnel(models.Model):
    ROLES = [
        ("medecin", "Médecin"),
        ("infirmier", "Infirmier/Infirmière"),
        ("secretaire", "Secrétaire"),
        ("admin", "Administrateur"),
    ]
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    role = models.CharField(max_length=20, choices=ROLES)
    specialite = models.CharField(max_length=100, blank=True)
    contact = models.CharField(max_length=30, blank=True)

    def __str__(self):
        return f"{self.nom} {self.prenom} - {self.get_role_display()}"
