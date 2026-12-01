from django.contrib import admin                          
from rest_framework.routers import DefaultRouter
from django.urls import path, include
from django.contrib.auth.views import LoginView, LogoutView
from ExpeditionApp.views import register
from ExpeditionApp.api_views import ExpeditionViewSet
from OffreApp.api_views import OffreViewSet
from EntrepriseApp.api_views import EntrepriseViewSet
from VehiculeApp.api_views import VehiculeViewSet
from rest_framework.authtoken.views import obtain_auth_token

router = DefaultRouter()
router.register('expeditions', ExpeditionViewSet, basename='expedition')
router.register('vehicules',VehiculeViewSet, basename='vehicule')
router.register('offres',OffreViewSet, basename='offre')
router.register('entreprises', EntrepriseViewSet, basename='entreprise')
#                                  

urlpatterns = [
    path('admin/', admin.site.urls),

    # Applications
    path('expedition/', include('ExpeditionApp.urls')),
    path('entreprises/', include('EntrepriseApp.urls')),
    path('offres/', include('OffreApp.urls')),
    path('vehicules/', include('VehiculeApp.urls')),

    # Connexion
    path('login/', LoginView.as_view(
        template_name='expedition/login.html'
    ), name='login'),

    # Déconnexion
    path('logout/', LogoutView.as_view(), name='logout'),

    # Inscription
    path('register/', register, name='register'),

    # API REST
    path('api/', include(router.urls)),
    path('api-auth/', include('rest_framework.urls')),
    path('api/auth/token/', obtain_auth_token),
]