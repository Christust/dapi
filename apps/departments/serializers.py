from rest_framework import serializers
from .models import Department

class DepartmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Department
        exclude = ["user", "created_at", "modified_at", "deleted_at"]

    def validate(self, data):
        
        current_user = self.context["current_user"]
        from apps.base.helpers import console_log
        console_log(current_user)
        if current_user.is_anonymous:
            raise serializers.ValidationError(
                {"user": "El usuario actual es requerido"}
            )
        data['user'] = current_user
        return data


class DepartmentOutSerializer(serializers.ModelSerializer):
    class Meta:
        model = Department
        exclude = ["created_at", "modified_at", "deleted_at"]
