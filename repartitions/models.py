from django.db import models
from django.conf import settings
from structures.models import Cours, Local

class Repartition(models.Model):
    # Énumération pour le type de séance (CM, TD, TP)
    class TypeSeance(models.TextChoices):
        CM = 'CM', 'Cours Magistral'
        TD = 'TD', 'Travaux Dirigés'
        TP = 'TP', 'Travaux Pratiques'

    cours = models.ForeignKey(Cours, on_delete=models.RESTRICT, related_name='repartitions')
    # On utilise settings.AUTH_USER_MODEL pour cibler dynamiquement notre modèle Utilisateur personnalisé
    enseignant = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.RESTRICT, related_name='repartitions')
    local = models.ForeignKey(Local, on_delete=models.RESTRICT, related_name='repartitions')
    
    type_seance = models.CharField(max_length=2, choices=TypeSeance.choices)
    nb_heures = models.DecimalField(max_digits=5, decimal_places=2)
    annee_universitaire = models.CharField(max_length=9) # Exemple: "2025-2026"

    class Meta:
        # Contrainte d'unicité : Un enseignant ne peut pas avoir deux répartitions pour le même cours, 
        # le même type de séance sur la même année universitaire.
        unique_together = ('cours', 'enseignant', 'type_seance', 'annee_universitaire')

    def __str__(self):
        return f"{self.enseignant.last_name} - {self.cours.code_cours} ({self.type_seance}) : {self.nb_heures}h"


class Prevision(models.Model):
    annee_previsionnelle = models.CharField(max_length=9) # Exemple: "2026-2027"
    cours = models.ForeignKey(Cours, on_delete=models.CASCADE, related_name='previsions')
    
    # Peut être nul si le cours prévu pour l'année prochaine n'a pas encore d'enseignant affecté
    enseignant = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, related_name='previsions')
    
    type_seance = models.CharField(max_length=2, choices=Repartition.TypeSeance.choices)
    charge_estimee = models.DecimalField(max_digits=5, decimal_places=2)

    def __str__(self):
        return f"Prévision {self.annee_previsionnelle} - {self.cours.code_cours} : {self.charge_estimee}h"