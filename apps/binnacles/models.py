from django.db import models
from django.conf import settings
from apps.base.models import BaseModel
from apps.base.enums import CRUD_Action

# Create your models here.
class Binnacle(BaseModel):
    action = models.CharField(max_length=20, choices=CRUD_Action.choices, null=False, blank=False)
    table_name = models.CharField(max_length=50, null=False, blank=False)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, null=False, blank=False)
    record_id = models.PositiveIntegerField(null=True, blank=True)

    def __str__(self):
        return f"Binnacle - Table: {self.table_name} - Accion: {self.action} - Usuario: {self.user} - Record ID: {self.record_id}"

    class Meta:
        verbose_name = "Binnacle"
        verbose_name_plural = "Binnacles"
