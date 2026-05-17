from django.db import models
from django.contrib.auth.models import AbstractUser

class Utilisateur(AbstractUser):
    # Définition des rôles sous forme d'énumération (similaire au TYPE ENUM de PostgreSQL)
    class Role(models.TextChoices):
        ADMINISTRATEUR = 'Administrateur', 'Administrateur'
        CHEF_DEPARTEMENT = 'ChefDepartement', 'Chef de Département'
        ENSEIGNANT = 'Enseignant', 'Enseignant'

    # Remplacement du champ 'username' par l'email pour une connexion plus moderne
    email = models.EmailField(unique=True, max_length=150)
    role = models.CharField(
        max_length=20, 
        choices=Role.choices, 
        default=Role.ENSEIGNANT
    )

    # Configuration pour utiliser l'email comme identifiant principal
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username', 'first_name', 'last_name']

    def __str__(self):
        return f"{self.last_name} {self.first_name} ({self.role})"