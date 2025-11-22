from django.db import models
from django.conf import settings
from apps.base.models import BaseModel

# Create your models here.
class Department(BaseModel):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, null=False, blank=False)

    title = models.CharField(max_length=50, null=False, blank=False)
    leader = models.CharField(max_length=100, null=False, blank=False)
    leader_number = models.IntegerField(null=True, blank=True)
    extension = models.IntegerField(null=True, blank=True)

    def __str__(self):
        return f"Department - Title: {self.title} - Leader: {self.leader} - Leader Number: {self.leader_number} - Extension: {self.extension}"

    class Meta:
        verbose_name = "Department"
        verbose_name_plural = "Departments"
