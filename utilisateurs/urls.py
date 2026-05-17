# utilisateurs/urls.py
from django.urls import path
from .views import LoginView
from rest_framework_simplejwt.views import TokenRefreshView

urlpatterns = [
    # Endpoint pour se connecter (génère le Token)
    path('login/', LoginView.as_view(), name='token_obtain_pair'),
    
    # Endpoint pour rafraîchir le token d'accès quand il expire
    path('login/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]