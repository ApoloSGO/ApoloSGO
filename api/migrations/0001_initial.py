from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):
    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="Project",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(max_length=120)),
                ("description", models.TextField(blank=True)),
                ("repository_url", models.URLField(blank=True)),
                ("status", models.CharField(default="active", max_length=20)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("updated_at", models.DateTimeField(auto_now=True)),
            ],
        ),
        migrations.CreateModel(
            name="Version",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("number", models.CharField(max_length=30)),
                ("title", models.CharField(max_length=140)),
                ("summary", models.TextField(blank=True)),
                (
                    "stage",
                    models.CharField(
                        choices=[("draft", "Rascunho"), ("review", "Em revisão"), ("released", "Publicado")],
                        default="draft",
                        max_length=10,
                    ),
                ),
                ("release_date", models.DateField(blank=True, null=True)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("updated_at", models.DateTimeField(auto_now=True)),
                (
                    "project",
                    models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="versions", to="api.project"),
                ),
            ],
            options={"ordering": ["-created_at"], "unique_together": {("project", "number")}},
        ),
        migrations.CreateModel(
            name="ChangeItem",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                (
                    "type",
                    models.CharField(
                        choices=[("feature", "Feature"), ("fix", "Bug fix"), ("docs", "Documentação"), ("refactor", "Refatoração")],
                        max_length=20,
                    ),
                ),
                ("description", models.TextField()),
                ("author", models.CharField(blank=True, max_length=100)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                (
                    "version",
                    models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="changes", to="api.version"),
                ),
            ],
            options={"ordering": ["-created_at"]},
        ),
    ]
