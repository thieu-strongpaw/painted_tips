from django.conf import settings
from django.db import models

class PolishItem(models.Model):
    owner = models.ForeignKey(
            settings.AUTH_USER_MODEL,
            on_delete=models.CASCADE,
            related_name="polish_items",
            )
    brand = models.CharField(max_length=100)
    name = models.CharField(max_length=100)
    color = models.CharField(max_length=100, blank=True)
    condition = models.CharField(max_length=50)
    notes = models.TextField(blank=True)
    is_for_sale = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.brand} - {self.name}"
