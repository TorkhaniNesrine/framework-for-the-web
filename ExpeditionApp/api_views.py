from rest_framework import viewsets
from ExpeditionApp.models import Expedition
from ExpeditionApp.serializers import ExpeditionSerializer

class ExpeditionViewSet(viewsets.ModelViewSet):
    serializer_class = ExpeditionSerializer
    queryset = Expedition.objects.all().order_by('-created_at')   