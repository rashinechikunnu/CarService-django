from rest_framework import serializers
from .models import manager_data


class ManagerSerializer(serializers.ModelSerializer):
    class Meta:
        model = manager_data
        fields = '__all__'
