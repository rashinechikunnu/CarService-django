from django.contrib import admin
from .models import customer_booking, WorkOrder


@admin.register(customer_booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('car_name', 'number_plate', 'user', 'schedule', 'status', 'created_at')
    list_filter = ('status',)
    search_fields = ('car_name', 'number_plate')


@admin.register(WorkOrder)
class WorkOrderAdmin(admin.ModelAdmin):
    list_display = (
        'id', 'Name_manager', 'customer_booking_id', 'service_type',
        'work_status', 'payment_status', 'assigned_at'
    )
    list_filter = ('work_status', 'payment_status', 'service_type')
    search_fields = ('Name_manager__Name',)
    readonly_fields = ('assigned_at', 'accepted_at', 'completed_at')
