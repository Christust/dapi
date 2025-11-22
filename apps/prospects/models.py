from django.db import models
from django.conf import settings
from apps.base.models import BaseModel
from apps.catalogs.models import Catalog

# Create your models here.
class Prospect(BaseModel):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, null=False, blank=False)
    prospect_status = models.ForeignKey(Catalog, on_delete=models.CASCADE, null=False, blank=False)

    name = models.CharField(max_length=50, null=False, blank=False)
    last_name = models.CharField(max_length=100, null=True, blank=True)
    curp = models.CharField(max_length=100, null=True, blank=True, unique=True)

    def __str__(self):
        return f"Prospect - Name: {self.name} {self.last_name} - CURP: {self.curp}"

    class Meta:
        verbose_name = "Prospect"
        verbose_name_plural = "Prospects"
