from rest_framework import viewsets
from OffreApp.models import Offre
from OffreApp.serializers import OffreSerializer

class OffreViewSet(viewsets.ModelViewSet):
    serializer_class = OffreSerializer
    queryset = Offre.objects.all().order_by('-created_at')   