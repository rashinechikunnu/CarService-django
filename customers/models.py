from django.db import models
from django.conf import settings


class Customer_data(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='customer_profile')
    Name = models.CharField(max_length=100)
    phone_number = models.CharField(max_length=15)
    email = models.EmailField()
    license_no = models.CharField(max_length=20)

    def __str__(self):
        return self.Name

    class Meta:
        verbose_name = 'Customer Profile'
        verbose_name_plural = 'Customer Profiles'


class Vehicle(models.Model):
    VEHICLE_TYPES = (
        ("sedan", "Sedan"),
        ("SUV", "SUV"),
        ("hatchback", "Hatchback"),
        ("others", "Others"),
    )
    customer = models.ForeignKey(Customer_data, on_delete=models.CASCADE, related_name='vehicles')
    car_name = models.CharField(max_length=100)
    number_plate = models.CharField(max_length=20)
    vehicle_type = models.CharField(max_length=20, choices=VEHICLE_TYPES, default='sedan')

    def __str__(self):
        return f"{self.car_name} ({self.number_plate})"

    class Meta:
        verbose_name = 'Vehicle'
        verbose_name_plural = 'Vehicles'
