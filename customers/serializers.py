from rest_framework import serializers
from .models import Customer_data, Vehicle


class CustomerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Customer_data
        fields = '__all__'


class VehicleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Vehicle
        fields = '__all__'
