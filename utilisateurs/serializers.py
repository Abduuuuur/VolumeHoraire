# utilisateurs/serializers.py
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from rest_framework import serializers

class MonTokenObtainPairSerializer(TokenObtainPairSerializer):
    @classmethod
    def get_token(cls, user):
        token = super().get_token(user)

        # Ajouter des données personnalisées dans le jeton (payload)
        token['nom'] = user.last_name
        token['prenom'] = user.first_name
        token['role'] = user.role
        return token

    def validate(self, attrs):
        # Cette méthode définit ce que l'API renvoie directement dans la réponse JSON
        data = super().validate(attrs)
        
        # On ajoute les infos de l'utilisateur en clair dans la réponse de l'API
        data['nom'] = self.user.last_name
        data['prenom'] = self.user.first_name
        data['email'] = self.user.email
        data['role'] = self.user.role
        return data