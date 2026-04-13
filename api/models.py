from django.db import models


class Project(models.Model):
    name = models.CharField(max_length=120)
    description = models.TextField(blank=True)
    repository_url = models.URLField(blank=True)
    status = models.CharField(max_length=20, default="active")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self) -> str:
        return self.name


class Version(models.Model):
    STAGES = [
        ("draft", "Rascunho"),
        ("review", "Em revisão"),
        ("released", "Publicado"),
    ]

    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name="versions")
    number = models.CharField(max_length=30)
    title = models.CharField(max_length=140)
    summary = models.TextField(blank=True)
    stage = models.CharField(max_length=10, choices=STAGES, default="draft")
    release_date = models.DateField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ("project", "number")
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return f"{self.project.name} - {self.number}"


class ChangeItem(models.Model):
    TYPES = [
        ("feature", "Feature"),
        ("fix", "Bug fix"),
        ("docs", "Documentação"),
        ("refactor", "Refatoração"),
    ]

    version = models.ForeignKey(Version, on_delete=models.CASCADE, related_name="changes")
    type = models.CharField(max_length=20, choices=TYPES)
    description = models.TextField()
    author = models.CharField(max_length=100, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return f"{self.version.number} - {self.type}"
