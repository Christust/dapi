from django.db import models
from django.conf import settings
from apps.base.models import BaseModel
from apps.prospects.models import Prospect
from apps.vacancies.models import Vacant

# Create your models here.
class Appointment(BaseModel):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, null=False, blank=False)
    prospect = models.ForeignKey(Prospect, on_delete=models.CASCADE, null=False, blank=False)
    vacant = models.ForeignKey(Vacant, on_delete=models.CASCADE, null=False, blank=False)

    appointment_date = models.DateTimeField(null=False, blank=False)

    def __str__(self):
        return f"Appointment - Prospect: {self.prospect.name} {self.prospect.last_name} - Vacant: {self.vacant.job_position.title} - Date: {self.appointment_date}"

    class Meta:
        verbose_name = "Appointment"
        verbose_name_plural = "Appontments"
