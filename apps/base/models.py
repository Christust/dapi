from django.db import models
from .enums import Status

# Create your models here.
class BaseModel(models.Model):
    id = models.AutoField(primary_key=True)
    status = models.CharField("Estado", max_length=20, choices=Status.choices, default=Status.ACTIVE)
    created_at = models.DateField("Fecha de creación", auto_now_add=True)
    modified_at = models.DateField("Fecha de modificación", auto_now=True)
    deleted_at = models.DateField("Fecha de eliminación", null=True, blank=True)

    class Meta:
        abstract = True
        verbose_name = "Modelo base"
        verbose_name_plural = "Modelos base"
