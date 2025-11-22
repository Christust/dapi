from django.db import models
from apps.base import enums
from apps.base.models import BaseModel

# Create your models here.
class Catalog(BaseModel):
    value = models.CharField(max_length=30, null=False, blank=False)
    status = models.CharField(choices=enums.Status.choices, max_length=20, default=enums.Status.ACTIVE)
    catalog_type = models.CharField(max_length=30, choices=enums.CatalogType.choices, null=False, blank=False)

    def __str__(self):
        return self.value
    
    def natural_key(self):
        return self.value
    
    class Meta:
        verbose_name = "Catalog"
        verbose_name_plural = "Catalogs"