from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from django.db import IntegrityError, transaction
from django.test import SimpleTestCase, TestCase
from django.urls import reverse

from .models import Lab, MediaAsset, Station, StationContent, StationContentType


class StationDataModelTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        owner = get_user_model().objects.create_user(username="labor")
        lab = Lab.objects.create(owner=owner, name="Robotiklabor")
        cls.station = Station.objects.create(lab=lab, title="Roboterarm")
        cls.media = MediaAsset.objects.create(
            storage_key="stations/greifer.mp4",
            original_filename="greifer.mp4",
            content_type="video/mp4",
            byte_size=1024,
        )

    def test_station_publication_and_module_order(self):
        self.assertFalse(self.station.is_published)
        station_id = self.station.pk
        self.station.is_published = True
        self.station.save(update_fields=["is_published"])
        self.assertTrue(Station.objects.get(pk=station_id).is_published)

        modules = [
            StationContent(position=2, type=StationContentType.RICH_TEXT, content={"html": "<p>Ende</p>"}),
            StationContent(position=0, type=StationContentType.RICH_TEXT, content={"html": "<p>Start</p>"}),
            StationContent(position=1, type=StationContentType.VIDEO, content={"title": "Greifer"}, media=self.media),
        ]
        for module in modules:
            module.station = self.station
            module.full_clean()
            module.save()

        self.assertEqual(list(self.station.modules.values_list("position", flat=True)), [0, 1, 2])
        self.assertEqual(self.station.modules.get(position=1).media_id, self.media.pk)

    def test_model_rejects_invalid_type_specific_fields(self):
        for content_type, content in (
            (StationContentType.LINK, {"label": "Anleitung"}),
            (StationContentType.CODE, {"title": "Caesar", "javascript": " "}),
            (StationContentType.RICH_TEXT, {"html": 42}),
        ):
            with self.subTest(content_type=content_type):
                module = StationContent(
                    station=self.station, position=0, type=content_type, content=content
                )
                with self.assertRaises(ValidationError) as raised:
                    module.full_clean()
                self.assertIn("content", raised.exception.message_dict)

    def test_database_enforces_module_constraints(self):
        values = {
            "station": self.station,
            "position": 0,
            "type": StationContentType.RICH_TEXT,
            "content": {"html": "<p>Start</p>"},
        }
        StationContent.objects.create(**values)
        for invalid_fields in (
            {"position": 0},
            {"position": -1},
            {"position": 1, "type": "unknown"},
            {"position": 1, "content": ["kein JSON-Objekt"]},
            {"position": 1, "type": StationContentType.VIDEO, "content": {"title": "Greifer"}},
            {"position": 1, "media": self.media},
        ):
            with self.subTest(invalid_fields=invalid_fields):
                with self.assertRaises(IntegrityError), transaction.atomic():
                    StationContent.objects.create(**(values | invalid_fields))


class PublicStationTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        owner = get_user_model().objects.create_user(username="stationsbesuch")
        lab = Lab.objects.create(owner=owner, name="Robotiklabor")
        cls.station = Station.objects.create(
            lab=lab, title="Greifarm", is_published=True
        )
        cls.draft = Station.objects.create(lab=lab, title="Entwurf")
        cls.detail_url = reverse("stations:detail", args=[cls.station.pk])
        cls.list_url = reverse("stations:list")

    def add_rich_text(self, position, html):
        return StationContent.objects.create(
            station=self.station,
            position=position,
            type=StationContentType.RICH_TEXT,
            content={"html": html},
        )

    def assert_station_not_found(self, response):
        self.assertContains(
            response, '<a href="/stationen/">Zur Stationsübersicht</a>',
            html=True, status_code=404,
        )

    def test_anonymous_detail_displays_rich_text_in_position_order(self):
        self.add_rich_text(2, "<p>Zweiter Abschnitt</p>")
        self.add_rich_text(0, "<h2>Erster Abschnitt</h2>")
        StationContent.objects.create(
            station=self.station,
            position=1,
            type=StationContentType.LINK,
            content={"label": "Separates Linkmodul", "url": "https://example.org"},
        )

        response = self.client.get(self.detail_url)
        self.assertContains(response, "<h1>Greifarm</h1>", html=True)
        self.assertContains(response, "<p>Robotiklabor</p>", html=True)
        self.assertNotContains(response, "Separates Linkmodul")
        self.assertContains(response, "<h2>Erster Abschnitt</h2>", html=True)
        self.assertContains(response, "<p>Zweiter Abschnitt</p>", html=True)
        self.assertLess(
            response.content.index(b"Erster Abschnitt"),
            response.content.index(b"Zweiter Abschnitt"),
        )

    def test_title_change_and_deactivation_keep_the_same_url(self):
        overview = self.client.get(self.list_url)
        self.assertContains(overview, f'<a href="{self.detail_url}">Greifarm</a>', html=True)
        self.assertNotContains(overview, self.draft.title)

        self.station.title = "Neuer Greifarm"
        self.station.save(update_fields=["title"])
        self.assertContains(self.client.get(self.detail_url), "<h1>Neuer Greifarm</h1>", html=True)

        self.station.is_published = False
        self.station.save(update_fields=["is_published"])
        self.assertNotContains(self.client.get(self.list_url), self.detail_url)
        detail = self.client.get(self.detail_url)
        self.assert_station_not_found(detail)
        self.assertNotContains(detail, "Neuer Greifarm", status_code=404)

    def test_invalid_and_unknown_ids_get_station_404(self):
        for station_id in ("unbekannt", "-1", "9223372036854775808", self.draft.pk + 1):
            with self.subTest(station_id=station_id):
                self.assert_station_not_found(self.client.get(f"/stationen/{station_id}/"))

    def test_sanitized_rich_text_keeps_formatting_and_http_links(self):
        module = self.add_rich_text(
            0,
            '<h2>Aufgabe</h2><p onclick="marker()"><strong>Hinweis</strong></p>'
            '<ul><li>Eintrag</li></ul><ol><li>Schritt</li></ol>'
            '<a href="https://example.org">HTTPS</a><a href="http://example.org">HTTP</a>'
            '<a href="javascript:void(0)">Unsicher</a><a href="/intern/">Relativ</a>'
            '<script>script_marker</script>',
        )

        response = self.client.get(self.detail_url)
        for fragment in (
            "<h2>Aufgabe</h2>",
            "<p><strong>Hinweis</strong></p>",
            "<ul><li>Eintrag</li></ul>",
            "<ol><li>Schritt</li></ol>",
            'href="https://example.org"',
            'href="http://example.org"',
        ):
            self.assertContains(response, fragment)
        for fragment in ("onclick", "javascript:", 'href="/intern/"', "<script", "script_marker"):
            self.assertNotContains(response, fragment)
        self.assertEqual(StationContent.objects.get(pk=module.pk).content, module.content)


class WelcomeDemoTests(SimpleTestCase):
    def test_demo_route_is_still_available(self):
        response = self.client.get("/beispiellabor/stationen/willkommen/")
        self.assertContains(response, "Willkommen im Labor")
