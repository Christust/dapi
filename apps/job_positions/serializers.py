from rest_framework import serializers
from .models import JobPosition

class JobPositionSerializer(serializers.ModelSerializer):
    class Meta:
        model = JobPosition
        exclude = ["created_at", "modified_at", "deleted_at"]


class JobPositionOutSerializer(serializers.ModelSerializer):
    class Meta:
        model = JobPosition
        exclude = ["created_at", "modified_at", "deleted_at"]
