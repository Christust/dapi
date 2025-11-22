from django.db import models
from django.conf import settings
from apps.base.models import BaseModel
from apps.job_positions.models import JobPosition

# Create your models here.
class Vacant(BaseModel):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, null=False, blank=False)
    job_position = models.ForeignKey(JobPosition, on_delete=models.CASCADE, null=False, blank=False)

    upper_limit = models.FloatField(null=False, blank=False)
    lower_limit = models.FloatField(null=False, blank=False)

    vacancies_available = models.IntegerField(null=False, blank=False)

    def __str__(self):
        return f"Vacant - Job Position: {self.job_position.title} - Vacancies Available: {self.vacancies_available}"

    class Meta:
        verbose_name = "Vacant"
        verbose_name_plural = "Vacancies"
