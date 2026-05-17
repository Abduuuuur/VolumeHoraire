# structures/serializers.py
from rest_framework import serializers
from .models import Local, Filiere, Module, Cours

class LocalSerializer(serializers.ModelSerializer):
    class Meta:
        model = Local
        fields = '__all__'

class CoursSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cours
        fields = '__all__'

class ModuleSerializer(serializers.ModelSerializer):
    # Permet d'inclure les détails des cours associés à ce module (optionnel, pratique pour Next.js)
    cours = CoursSerializer(many=True, read_only=True)

    class Meta:
        model = Module
        fields = ['code_module', 'intitulaire', 'filiere', 'cours']

class FiliereSerializer(serializers.ModelSerializer):
    modules = ModuleSerializer(many=True, read_only=True)

    class Meta:
        model = Filiere
        fields = ['code_filiere', 'intitulaire_filiere', 'modules']