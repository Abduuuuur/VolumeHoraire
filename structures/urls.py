# structures/urls.py
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import LocalViewSet, FiliereViewSet, ModuleViewSet, CoursViewSet

router = DefaultRouter()
router.register(r'locaux', LocalViewSet)
router.register(r'filieres', FiliereViewSet)
router.register(r'modules', ModuleViewSet)
router.register(r'cours', CoursViewSet)

urlpatterns = [
    path('', include(router.urls)),
]