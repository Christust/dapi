from rest_framework import serializers
from .models import Vacant

class VacantSerializer(serializers.ModelSerializer):
    class Meta:
        model = Vacant
        exclude = ["created_at", "modified_at", "deleted_at"]


class VacantOutSerializer(serializers.ModelSerializer):
    class Meta:
        model = Vacant
        exclude = ["created_at", "modified_at", "deleted_at"]
