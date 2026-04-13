from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import ChangeItemViewSet, ProjectViewSet, VersionViewSet

router = DefaultRouter()
router.register("projects", ProjectViewSet, basename="project")
router.register("versions", VersionViewSet, basename="version")
router.register("changes", ChangeItemViewSet, basename="change")

urlpatterns = [
    path("", include(router.urls)),
]
