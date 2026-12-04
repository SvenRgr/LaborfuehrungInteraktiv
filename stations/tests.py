from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from django.db import IntegrityError, transaction
from django.test import Client, SimpleTestCase, TestCase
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


class StationEditorTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        users = get_user_model().objects
        cls.password = "passwort-fuer-redaktionstest"
        cls.owner = users.create_user(username="redaktion", password=cls.password)
        cls.other = users.create_user(username="fremdes-konto")
        lab = Lab.objects.create(owner=cls.owner, name="Testlabor")
        cls.station = Station.objects.create(
            lab=lab, title="Greifarm", is_published=True
        )
        cls.later_module = StationContent.objects.create(
            station=cls.station,
            position=2,
            type=StationContentType.RICH_TEXT,
            content={"html": "<p>Zweiter Abschnitt</p>"},
        )
        cls.module = StationContent.objects.create(
            station=cls.station,
            position=1,
            type=StationContentType.RICH_TEXT,
            content={"html": "<p>Erster Abschnitt</p>"},
        )
        cls.link_module = StationContent.objects.create(
            station=cls.station,
            position=3,
            type=StationContentType.LINK,
            content={"label": "Externe Quelle", "url": "https://example.org"},
        )
        cls.edit_url = reverse("stations:edit_station", args=[cls.station.pk])
        cls.detail_url = reverse("stations:detail", args=[cls.station.pk])

    def test_owner_can_log_in_edit_and_see_saved_content(self):
        login = self.client.get(self.edit_url, follow=True)
        login_url = reverse("stations:login")
        self.assertRedirects(login, f"{login_url}?next={self.edit_url}")
        self.assertContains(login, f'name="next" value="{self.edit_url}"')
        self.assertNotContains(self.client.get(self.detail_url), self.edit_url)

        editor = self.client.post(
            login_url,
            {"username": self.owner.username, "password": self.password, "next": self.edit_url},
            follow=True,
        )
        self.assertRedirects(editor, self.edit_url)
        self.assertEqual(
            [(module.pk, form["html"].value()) for module, form in editor.context["module_forms"]],
            [
                (self.module.pk, self.module.content["html"]),
                (self.later_module.pk, self.later_module.content["html"]),
            ],
        )
        self.assertContains(editor, "Modul speichern", count=2)
        for module in (self.module, self.later_module):
            self.assertContains(editor, f'for="module-{module.pk}-html"')
            self.assertContains(editor, f'name="module_id" value="{module.pk}"')
        self.assertContains(self.client.get(self.detail_url), f'href="{self.edit_url}"')

        updated_html = "<h2>Neuer Inhalt</h2>"
        response = self.client.post(
            self.edit_url, {"module_id": self.later_module.pk, "html": updated_html}, follow=True
        )
        self.assertRedirects(response, self.edit_url)
        self.assertContains(response, "Der Inhalt wurde gespeichert.")
        forms = dict(response.context["module_forms"])
        self.assertEqual(forms[self.later_module]["html"].value(), updated_html)
        self.module.refresh_from_db()
        self.later_module.refresh_from_db()
        self.assertEqual(self.module.content, {"html": "<p>Erster Abschnitt</p>"})
        self.assertEqual(self.later_module.content, {"html": updated_html})
        self.assertContains(Client().get(self.detail_url), updated_html, html=True)

    def test_anonymous_and_other_accounts_cannot_save(self):
        data = {"module_id": self.module.pk, "html": "Änderung"}
        self.assertEqual(self.client.post(self.edit_url, data).status_code, 302)
        self.client.force_login(self.other)
        self.assertNotContains(self.client.get(self.detail_url), self.edit_url)
        self.assertEqual(self.client.get(self.edit_url).status_code, 404)
        self.assertEqual(self.client.post(self.edit_url, data).status_code, 404)
        self.module.refresh_from_db()
        self.assertEqual(self.module.content, {"html": "<p>Erster Abschnitt</p>"})

    def test_owner_can_edit_a_draft_but_cannot_save_empty_content(self):
        self.station.is_published = False
        self.station.save(update_fields=["is_published"])
        self.client.force_login(self.owner)
        self.assertEqual(self.client.get(self.detail_url).status_code, 404)
        self.assertContains(self.client.get(self.edit_url), "Greifarm bearbeiten")

        response = self.client.post(self.edit_url, {"module_id": self.later_module.pk, "html": " "})
        forms = dict(response.context["module_forms"])
        self.assertFormError(forms[self.later_module], "html", "Gib einen Inhalt ein.")
        self.assertFalse(forms[self.module].is_bound)
        self.module.refresh_from_db()
        self.later_module.refresh_from_db()
        self.assertEqual(self.module.content, {"html": "<p>Erster Abschnitt</p>"})
        self.assertEqual(self.later_module.content, {"html": "<p>Zweiter Abschnitt</p>"})

        self.assertRedirects(
            self.client.post(
                self.edit_url, {"module_id": self.module.pk, "html": "<p>Überarbeiteter Entwurf</p>"}
            ),
            self.edit_url,
        )
        self.assertEqual(self.client.get(self.detail_url).status_code, 404)

    def test_owner_cannot_submit_a_missing_foreign_or_non_rich_text_module(self):
        another_station = Station.objects.create(lab=self.station.lab, title="Andere Station")
        foreign_module = StationContent.objects.create(
            station=another_station,
            position=1,
            type=StationContentType.RICH_TEXT,
            content={"html": "<p>Anderer Stationsinhalt</p>"},
        )
        self.client.force_login(self.owner)
        for target in ({}, {"module_id": foreign_module.pk}, {"module_id": self.link_module.pk}):
            with self.subTest(target=target):
                response = self.client.post(self.edit_url, {**target, "html": "<p>Änderung</p>"})
                self.assertEqual(response.status_code, 404)
        foreign_module.refresh_from_db()
        self.link_module.refresh_from_db()
        self.module.refresh_from_db()
        self.assertEqual(foreign_module.content, {"html": "<p>Anderer Stationsinhalt</p>"})
        self.assertEqual(self.link_module.content, {"label": "Externe Quelle", "url": "https://example.org"})
        self.assertEqual(self.module.content, {"html": "<p>Erster Abschnitt</p>"})

    def test_owner_needs_a_csrf_token_to_save(self):
        client = Client(enforce_csrf_checks=True)
        client.force_login(self.owner)
        self.assertEqual(client.get(self.edit_url).status_code, 200)
        data = {"module_id": self.module.pk, "html": "<p>Aktualisiert</p>"}
        self.assertEqual(client.post(self.edit_url, data).status_code, 403)
        response = client.post(
            self.edit_url,
            {**data, "csrfmiddlewaretoken": client.cookies["csrftoken"].value},
        )
        self.assertRedirects(response, self.edit_url, fetch_redirect_response=False)

    def test_logout_requires_a_protected_post_and_ends_the_session(self):
        client = Client(enforce_csrf_checks=True)
        client.force_login(self.owner)
        logout_url = reverse("stations:logout")
        editor = client.get(self.edit_url)
        self.assertContains(editor, f'<form method="post" action="{logout_url}">')
        self.assertContains(editor, "Abmelden")
        self.assertEqual(client.get(logout_url).status_code, 405)
        self.assertEqual(client.post(logout_url).status_code, 403)
        self.assertEqual(client.get(self.edit_url).status_code, 200)

        overview = client.post(
            logout_url,
            {"csrfmiddlewaretoken": client.cookies["csrftoken"].value},
            follow=True,
        )
        self.assertRedirects(overview, reverse("stations:list"))
        self.assertContains(overview, "Redaktion anmelden")
        self.assertNotContains(overview, "Abmelden")
        login_url = reverse("stations:login")
        self.assertRedirects(client.get(self.edit_url), f"{login_url}?next={self.edit_url}")

    def test_station_without_rich_text_has_no_editor(self):
        self.station.modules.all().delete()
        self.client.force_login(self.owner)
        self.assertNotContains(self.client.get(self.detail_url), self.edit_url)
        self.assertContains(
            self.client.get(self.edit_url), "Zur Stationsübersicht", status_code=404
        )


class WelcomeDemoTests(SimpleTestCase):
    def test_demo_route_is_still_available(self):
        response = self.client.get("/beispiellabor/stationen/willkommen/")
        self.assertContains(response, "Willkommen im Labor")
