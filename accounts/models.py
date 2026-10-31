from django.contrib.auth.models import AbstractUser
from django.db import models


class CustomUser(AbstractUser):
    profile_picture = models.ImageField(
            upload_to='profile_pics/',
            blank=True,
            null=True,
            )
    bio = models.CharField(
            max_length=255,
            help_text="Short Description of user",
            blank=True,
            )
