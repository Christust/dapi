from django.db import models
from django.conf import settings
from apps.base.models import BaseModel
from apps.departments.models import Department

# Create your models here.
class JobPosition(BaseModel):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, null=False, blank=False)
    department = models.ForeignKey(Department, on_delete=models.CASCADE, null=False, blank=False)

    title = models.CharField(max_length=50, null=False, blank=False)
    description = models.CharField(max_length=100, null=True, blank=True)

    def __str__(self):
        return f"Job Position - Title: {self.title}"

    class Meta:
        verbose_name = "Job Position"
        verbose_name_plural = "Job Positions"
