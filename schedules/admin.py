from django.contrib import admin
from .models import Schedule


@admin.register(Schedule)
class ScheduleAdmin(admin.ModelAdmin):
    list_display = ('date', 'starting_time', 'ending_time', 'is_available')
    list_filter = ('is_available', 'date')
