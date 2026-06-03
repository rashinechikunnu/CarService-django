from rest_framework import serializers
from .models import customer_booking, WorkOrder


class CustomerBookingSerializer(serializers.ModelSerializer):
    class Meta:
        model = customer_booking
        fields = '__all__'


class WorkOrderSerializer(serializers.ModelSerializer):
    class Meta:
        model = WorkOrder
        fields = '__all__'
