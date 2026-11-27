from rest_framework import viewsets
from .models import Watch
from .serializer import WatchSerializer


class WatchViewSet(viewsets.ModelViewSet):
    queryset = Watch.objects.all()
    serializer_class = WatchSerializer