from django.db import models

class UserAccount(models.Model):
    ROLE_CHOICES = [
        ("admin", "Administrateur"),
        ("employe", "Employé"),
        ("police", "Police"),
        ("user", "Utilisateur"),
    ]

    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=100)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default="user")

    def __str__(self):
        return f"{self.nom} {self.prenom}"
