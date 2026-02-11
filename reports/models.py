from django.shortcuts import render

def index(request):
    return render(request, "reports/declare.html")

import uuid
from django.db import models

class LostPhone(models.Model):
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    numero = models.CharField(max_length=20)
    imei = models.CharField(max_length=20)
    email = models.EmailField()

    code_dossier = models.CharField(max_length=10, unique=True, editable=False)

    statut = models.CharField(
        max_length=20,
        choices=[
            ("en_attente", "En attente"),
            ("valide", "Validé"),
            ("en_cours", "En cours"),
            ("rejete", "Rejeté"),
        ],
        default="en_attente"
    )

    def save(self, *args, **kwargs):
        if not self.code_dossier:
            self.code_dossier = str(uuid.uuid4())[:8].upper()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.nom} {self.prenom} - {self.code_dossier}"
