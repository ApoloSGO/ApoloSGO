from django.contrib import admin

from .models import ChangeItem, Project, Version


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("name", "status", "updated_at")
    search_fields = ("name", "description")


@admin.register(Version)
class VersionAdmin(admin.ModelAdmin):
    list_display = ("project", "number", "title", "stage", "release_date")
    list_filter = ("stage", "release_date")
    search_fields = ("number", "title", "summary")


@admin.register(ChangeItem)
class ChangeItemAdmin(admin.ModelAdmin):
    list_display = ("version", "type", "author", "created_at")
    list_filter = ("type",)
    search_fields = ("description", "author")
