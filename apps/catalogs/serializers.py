from rest_framework import serializers
from .models import Catalog

class CatalogSerializer(serializers.ModelSerializer):
    class Meta:
        model = Catalog
        exclude = ["created_at", "modified_at", "deleted_at"]


class CatalogOutSerializer(serializers.ModelSerializer):
    class Meta:
        model = Catalog
        exclude = ["created_at", "modified_at", "deleted_at"]
