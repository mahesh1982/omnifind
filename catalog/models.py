from django.conf import settings
from django.db import models


class MediaItem(models.Model):

    class MediaType(models.TextChoices):
        TEXT = "TEXT", "Text document"
        IMAGE = "IMAGE", "Image"
        AUDIO = "AUDIO", "Audio"
        VIDEO = "VIDEO", "Video"

    class Status(models.TextChoices):
        UPLOADED = "UPLOADED", "Uploaded"
        PROCESSING = "PROCESSING", "Processing"
        INDEXED = "INDEXED", "Indexed"
        FAILED = "FAILED", "Failed"

    class AccessLevel(models.TextChoices):
        PUBLIC = "PUBLIC", "Public"
        INTERNAL = "INTERNAL", "Internal"
        RESTRICTED = "RESTRICTED", "Restricted"

    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    media_type = models.CharField(max_length=10, choices=MediaType.choices)
    file = models.FileField(upload_to="uploads/%Y/%m/")
    category = models.CharField(max_length=100, blank=True)
    tags = models.CharField(max_length=300, blank=True, help_text="Comma-separated, e.g. HR, Branch")
    language = models.CharField(max_length=10, default="en")
    access_level = models.CharField(max_length=10, choices=AccessLevel.choices, default=AccessLevel.INTERNAL)
    status = models.CharField(max_length=12, choices=Status.choices, default=Status.UPLOADED)

    uploaded_by = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.title} ({self.media_type})"