from django.conf import settings
from django.core.exceptions import ValidationError
from django.db import models
from django.db.models.lookups import Exact


class Lab(models.Model):
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="labs",
    )
    name = models.CharField()
    location = models.CharField(blank=True, null=True)

    def __str__(self):
        return self.name


class Station(models.Model):
    lab = models.ForeignKey(Lab, on_delete=models.PROTECT, related_name="stations")
    title = models.CharField()
    is_published = models.BooleanField(default=False, db_default=False)

    def __str__(self):
        return self.title


class MediaAsset(models.Model):
    storage_key = models.CharField(unique=True)
    original_filename = models.CharField()
    content_type = models.CharField()
    byte_size = models.PositiveBigIntegerField()

    def __str__(self):
        return self.original_filename


class StationContentType(models.TextChoices):
    RICH_TEXT = "rich_text", "Rich-Text"
    IMAGE = "image", "Bild"
    AUDIO = "audio", "Audio"
    VIDEO = "video", "Video"
    DOCUMENT = "document", "Dokument"
    LINK = "link", "Link"
    CODE = "code", "Code-Modul"


MEDIA_CONTENT_TYPES = (
    StationContentType.IMAGE,
    StationContentType.AUDIO,
    StationContentType.VIDEO,
    StationContentType.DOCUMENT,
)
REQUIRED_CONTENT_FIELDS = {
    StationContentType.RICH_TEXT: {"html"},
    StationContentType.IMAGE: {"alt_text"},
    StationContentType.AUDIO: {"title"},
    StationContentType.VIDEO: {"title"},
    StationContentType.DOCUMENT: {"label"},
    StationContentType.LINK: {"label", "url"},
    StationContentType.CODE: {"title"},
}
CODE_FIELDS = {"html", "css", "javascript"}
OPTIONAL_CONTENT_FIELDS = {
    StationContentType.IMAGE: {"caption"},
    StationContentType.CODE: CODE_FIELDS,
}


class StationContent(models.Model):
    station = models.ForeignKey(Station, on_delete=models.CASCADE, related_name="modules")
    position = models.IntegerField()
    type = models.CharField(max_length=9, choices=StationContentType.choices)
    content = models.JSONField()
    media = models.ForeignKey(
        MediaAsset,
        on_delete=models.PROTECT,
        related_name="modules",
        blank=True,
        null=True,
    )

    class Meta:
        ordering = ["position"]
        constraints = [
            models.UniqueConstraint(
                fields=["station", "position"],
                name="station_content_unique_position",
            ),
            models.CheckConstraint(
                condition=models.Q(position__gte=0),
                name="station_content_position_nonnegative",
            ),
            models.CheckConstraint(
                condition=models.Q(type__in=StationContentType.values),
                name="station_content_known_type",
            ),
            models.CheckConstraint(
                condition=Exact(
                    models.Func(
                        "content",
                        function="jsonb_typeof",
                        output_field=models.CharField(),
                    ),
                    models.Value("object"),
                ),
                name="station_content_is_object",
            ),
            models.CheckConstraint(
                condition=(
                    models.Q(type__in=MEDIA_CONTENT_TYPES, media__isnull=False)
                    | (~models.Q(type__in=MEDIA_CONTENT_TYPES) & models.Q(media__isnull=True))
                ),
                name="station_content_media_matches_type",
            ),
        ]

    def clean(self):
        super().clean()
        if not isinstance(self.type, str) or self.type not in REQUIRED_CONTENT_FIELDS:
            return

        errors = self._content_errors()
        if errors:
            raise ValidationError({"content": errors})

    def _content_errors(self):
        if not isinstance(self.content, dict):
            return ["Der Modulinhalt muss ein JSON-Objekt sein."]

        required_fields = REQUIRED_CONTENT_FIELDS[self.type]
        allowed_fields = required_fields | OPTIONAL_CONTENT_FIELDS.get(self.type, set())
        errors = []
        missing_fields = required_fields - self.content.keys()
        if missing_fields:
            errors.append(f"Pflichtfelder fehlen: {', '.join(sorted(missing_fields))}.")
        if self.content.keys() - allowed_fields:
            errors.append("Der Modulinhalt enthält Felder, die für diesen Typ nicht zulässig sind.")
        if any(not isinstance(value, str) for value in self.content.values()):
            errors.append("Die Felder des Modulinhalts müssen Zeichenketten sein.")
        elif self.type == StationContentType.CODE and not any(
            self.content.get(field, "").strip() for field in CODE_FIELDS
        ):
            errors.append("Gib mindestens HTML, CSS oder JavaScript ein.")
        return errors
