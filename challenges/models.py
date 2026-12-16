
from django.db import models

class Tag(models.Model):
    """CTF問題に付与するタグを管理するモデル。"""

    name = models.CharField(
        max_length=50,
        unique=True,
    )

    def __str__(self):
        return self.name
    

class Challenge(models.Model):
    """CTF問題の基本情報を管理するモデル。"""

    class Category(models.TextChoices):
        CRYPTO = "crypto", "Cryptography"
        FORENSICS = "forensics", "Forensics"
        LINUX = "linux", "Linux"
        NETWORK = "network", "Network"
        WEB = "web", "Web"

    class Difficulty(models.TextChoices):
        BEGINNER = "beginner", "初級"
        BEGINNER_INTERMEDIATE = "beginner-intermediate", "初中級"
        INTERMEDIATE = "intermediate", "中級"

    id = models.CharField(
        primary_key=True,
        max_length=32,
    )

    title = models.CharField(
        max_length=200,
    )

    category = models.CharField(
        max_length=20,
        choices=Category.choices,
    )

    difficulty = models.CharField(
        max_length=30,
        choices=Difficulty.choices,
    )

    flag = models.CharField(
        max_length=255,
    )

    tags = models.ManyToManyField(
        "Tag",
        related_name="challenges",
        blank=True,
    )

    is_published = models.BooleanField(
        default=False,
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
    )

    updated_at = models.DateTimeField(
        auto_now=True,
    )

    class Meta:
        ordering = ["category", "id"]
        indexes = [
            models.Index(
                fields=["category", "difficulty", "is_published"],
                name="challenge_filter_idx",
            ),
        ]

    def __str__(self):
        return f"{self.id}: {self.title}"
