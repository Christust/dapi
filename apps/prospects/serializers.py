from rest_framework import serializers
from .models import Prospect

class ProspectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Prospect
        exclude = ["created_at", "modified_at", "deleted_at"]


class ProspectOutSerializer(serializers.ModelSerializer):
    class Meta:
        model = Prospect
        exclude = ["created_at", "modified_at", "deleted_at"]
