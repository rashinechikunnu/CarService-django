from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('', include('accounts.urls')),
    path('', include('customers.urls')),
    path('', include('sellers.urls')),
    path('', include('schedules.urls')),
    path('', include('work_management.urls')),
    path('', include('payments.urls')),
    path('', include('feedback.urls')),
    path('', include('notifications.urls')),
    path('', include('dashboard.urls')),
    path('admin/', admin.site.urls),  # Placed last to prevent intercepting custom admin/ URLs
]
