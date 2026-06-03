from django.db import models
from django.conf import settings


class manager_data(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='seller_profile')
    Name = models.CharField(max_length=100)
    employee_no = models.CharField(max_length=10)
    contact = models.CharField(max_length=15)
    email = models.EmailField()
    specialization = models.CharField(
        max_length=100, blank=True, default='General',
        help_text='E.g. Engine, Brakes, Tyres, Electrical'
    )

    def __str__(self):
        return self.Name

    class Meta:
        verbose_name = 'Seller Profile'
        verbose_name_plural = 'Seller Profiles'
