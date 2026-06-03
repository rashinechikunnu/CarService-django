from django.contrib import admin
from .models import Login


@admin.register(Login)
class LoginAdmin(admin.ModelAdmin):
    list_display = ('username', 'email', 'is_staff', 'is_customer', 'is_manager', 'is_active')
    list_filter = ('is_staff', 'is_customer', 'is_manager', 'is_active')
    search_fields = ('username', 'email')
