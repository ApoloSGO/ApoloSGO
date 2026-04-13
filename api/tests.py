from django.test import TestCase

from .models import Project, Version


class VersionModelTest(TestCase):
    def test_version_string_representation(self):
        project = Project.objects.create(name="Core API")
        version = Version.objects.create(project=project, number="1.0.0", title="Primeira release")

        self.assertIn("1.0.0", str(version))
