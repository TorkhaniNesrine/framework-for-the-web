from rest_framework import viewsets
from ExpeditionApp.models import Expedition
from ExpeditionApp.serializers import ExpeditionSerializer

class ExpeditionViewSet(viewsets.ModelViewSet):
    serializer_class = ExpeditionSerializer
    queryset = Expedition.objects.all().order_by('-created_at')

    # ÉTAPE A4 : Ne plus faire confiance au client
    def perform_create(self, serializer):
        # On force l'entreprise à être celle de l'utilisateur connecté
        serializer.save(entreprise=self.request.user.entreprise)