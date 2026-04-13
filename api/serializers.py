from rest_framework import serializers

from .models import ChangeItem, Project, Version


class ChangeItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = ChangeItem
        fields = ["id", "version", "type", "description", "author", "created_at"]
        read_only_fields = ["id", "created_at"]


class VersionSerializer(serializers.ModelSerializer):
    changes = ChangeItemSerializer(many=True, read_only=True)

    class Meta:
        model = Version
        fields = [
            "id",
            "project",
            "number",
            "title",
            "summary",
            "stage",
            "release_date",
            "created_at",
            "updated_at",
            "changes",
        ]
        read_only_fields = ["id", "created_at", "updated_at"]


class ProjectSerializer(serializers.ModelSerializer):
    versions_count = serializers.IntegerField(source="versions.count", read_only=True)

    class Meta:
        model = Project
        fields = [
            "id",
            "name",
            "description",
            "repository_url",
            "status",
            "created_at",
            "updated_at",
            "versions_count",
        ]
        read_only_fields = ["id", "created_at", "updated_at", "versions_count"]
