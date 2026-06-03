from django.contrib import admin
from .models import Customer_data, Vehicle


@admin.register(Customer_data)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ('Name', 'phone_number', 'email', 'license_no', 'user')
    search_fields = ('Name', 'email', 'phone_number')


@admin.register(Vehicle)
class VehicleAdmin(admin.ModelAdmin):
    list_display = ('car_name', 'number_plate', 'vehicle_type', 'customer')
    search_fields = ('car_name', 'number_plate')
    list_filter = ('vehicle_type',)
