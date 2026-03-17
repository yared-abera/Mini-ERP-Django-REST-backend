"""
accounts/models.py
Custom User model extending AbstractUser.
"""
from django.contrib.auth.models import AbstractUser
from django.db import models


class CustomUser(AbstractUser):
    class Role(models.TextChoices):
        READER     = "reader",     "Reader"
        AUTHOR     = "author",     "Author"
        MODERATOR  = "moderator",  "Moderator"

    bio    = models.TextField(blank=True, default="")
    avatar = models.ImageField(upload_to="avatars/", blank=True, null=True)
    role   = models.CharField(
        max_length=20,
        choices=Role.choices,
        default=Role.READER,
    )

    def __str__(self):
        return self.username

    @property
    def is_author(self):
        return self.role == self.Role.AUTHOR

    @property
    def is_moderator(self):
        return self.role == self.Role.MODERATOR
