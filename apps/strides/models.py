from django.conf import settings
from django.db import models


class WalkBeacon(models.Model):

    class StrideType(models.TextChoices):
        PACK = "PACK", "Pack Walk"
        SAFE = "SAFE", "Safe Stride"
        CASUAL = "CASUAL", "Casual"
        TRAIL = "TRAIL", "Trail Loop"

    class PaceCategory(models.TextChoices):
        LEISURE = "LEISURE", "Leisure"
        BRISK = "BRISK", "Brisk"
        RUN = "RUN", "Run"

    host = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="walk_beacons",
    )
    stride_type = models.CharField(
        max_length=10,
        choices=StrideType.choices,
        default=StrideType.CASUAL,
    )
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True, default="")
    meetup_anchor = models.CharField(max_length=300, blank=True, default="")
    pace_category = models.CharField(
        max_length=10,
        choices=PaceCategory.choices,
        default=PaceCategory.LEISURE,
    )
    dog_friendly = models.BooleanField(default=False)
    dog_traits = models.JSONField(null=True, blank=True)
    scheduled_time = models.DateTimeField(null=True, blank=True)
    expires_at = models.DateTimeField(null=True, blank=True)
    geographic_scope = models.CharField(max_length=100, blank=True, default="")
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"[{self.stride_type}] {self.title}"
