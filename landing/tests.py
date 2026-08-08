from django.test import TestCase, override_settings
from django.urls import reverse

# En tests no corremos collectstatic, así que usamos un storage sin manifest.
# En producción sigue activo CompressedManifestStaticFilesStorage (ver settings).
TEST_STORAGES = {
    "default": {"BACKEND": "django.core.files.storage.FileSystemStorage"},
    "staticfiles": {
        "BACKEND": "django.contrib.staticfiles.storage.StaticFilesStorage",
    },
}


@override_settings(STORAGES=TEST_STORAGES)
class LandingTests(TestCase):
    def test_index_ok(self):
        resp = self.client.get(reverse("landing:index"))
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, "Sebastián Soto")

    def test_secciones_presentes(self):
        resp = self.client.get(reverse("landing:index"))
        for ancla in ["experiencia", "proyectos", "skills", "contacto"]:
            self.assertContains(resp, f'id="{ancla}"')
