from rest_framework import serializers
from .models import Appointment

class AppointmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Appointment
        exclude = ["created_at", "modified_at", "deleted_at"]


class AppointmentOutSerializer(serializers.ModelSerializer):
    class Meta:
        model = Appointment
        exclude = ["created_at", "modified_at", "deleted_at"]
