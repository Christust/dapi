from rest_framework import serializers
from .models import Binnacle

class BinnacleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Binnacle
        exclude = ["created_at", "modified_at", "deleted_at"]


class BinnacleOutSerializer(serializers.ModelSerializer):
    class Meta:
        model = Binnacle
        exclude = ["created_at", "modified_at", "deleted_at"]
