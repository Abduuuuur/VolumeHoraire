from django.db import models

class Local(models.Model):
    nom = models.CharField(max_length=50, unique=True)
    type_local = models.CharField(max_length=50) # Ex: Salle de cours, Amphi, Labo
    capacite = models.PositiveIntegerField()

    def __str__(self):
        return f"{self.nom} ({self.type_local} - Capacité: {self.capacite})"


class Filiere(models.Model):
    code_filiere = models.CharField(max_length=20, primary_key=True) # Ex: L-DSAI
    intitulaire_filiere = models.CharField(max_length=150, unique=True)

    def __str__(self):
        return self.intitulaire_filiere


class Module(models.Model):
    code_module = models.CharField(max_length=20, primary_key=True) # Ex: MOD-M101
    intitulaire = models.CharField(max_length=150)
    # Relation : Une Filière contient plusieurs Modules
    filiere = models.ForeignKey(Filiere, on_delete=models.CASCADE, related_name='modules')

    def __str__(self):
        return f"{self.code_module} - {self.intitulaire}"


class Cours(models.Model):
    code_cours = models.CharField(max_length=20, primary_key=True) # Ex: SQL-21c
    intitulaire_cours = models.CharField(max_length=150)
    volume_horaire_total = models.DecimalField(max_digits=5, decimal_places=2, default=0.00)
    # Relation : Un Module contient plusieurs Cours
    module = models.ForeignKey(Module, on_delete=models.CASCADE, related_name='cours')

    def __str__(self):
        return f"{self.code_cours} - {self.intitulaire_cours}"