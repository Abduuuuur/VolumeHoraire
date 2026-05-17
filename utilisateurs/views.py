# utilisateurs/views.py
from rest_framework_simplejwt.views import TokenObtainPairView
from .serializers import MonTokenObtainPairSerializer

class LoginView(TokenObtainPairView):
    serializer_class = MonTokenObtainPairSerializer