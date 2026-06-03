from django.contrib import admin
from .models import manager_data


@admin.register(manager_data)
class SellerAdmin(admin.ModelAdmin):
    list_display = ('Name', 'employee_no', 'contact', 'email', 'specialization', 'user')
    search_fields = ('Name', 'email', 'employee_no')
