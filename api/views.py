from rest_framework import filters, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import ChangeItem, Project, Version
from .serializers import ChangeItemSerializer, ProjectSerializer, VersionSerializer


class ProjectViewSet(viewsets.ModelViewSet):
    queryset = Project.objects.all().order_by("-updated_at")
    serializer_class = ProjectSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ["name", "description", "status"]

    @action(detail=True, methods=["get"])
    def timeline(self, request, pk=None):
        project = self.get_object()
        versions = project.versions.all().order_by("-created_at")
        data = VersionSerializer(versions, many=True).data
        return Response(data)


class VersionViewSet(viewsets.ModelViewSet):
    queryset = Version.objects.select_related("project").all()
    serializer_class = VersionSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["number", "title", "summary", "stage", "project__name"]
    ordering_fields = ["created_at", "release_date"]

    def get_queryset(self):
        queryset = super().get_queryset()
        project_id = self.request.query_params.get("project")
        stage = self.request.query_params.get("stage")
        if project_id:
            queryset = queryset.filter(project_id=project_id)
        if stage:
            queryset = queryset.filter(stage=stage)
        return queryset


class ChangeItemViewSet(viewsets.ModelViewSet):
    queryset = ChangeItem.objects.select_related("version", "version__project").all()
    serializer_class = ChangeItemSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ["description", "author", "type", "version__number"]

    def get_queryset(self):
        queryset = super().get_queryset()
        version_id = self.request.query_params.get("version")
        item_type = self.request.query_params.get("type")
        if version_id:
            queryset = queryset.filter(version_id=version_id)
        if item_type:
            queryset = queryset.filter(type=item_type)
        return queryset
