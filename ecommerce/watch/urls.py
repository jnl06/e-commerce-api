from django.urls import path, include
from rest_framework import routers
from .views import WatchViewSet

router = routers.DefaultRouter()
router.register(r'watch', WatchViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
