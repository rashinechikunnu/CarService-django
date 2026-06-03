from django.urls import path
from . import views

urlpatterns = [
    path('customer/notifications/', views.customer_notifications, name='customer_notifications'),
    path('seller/notifications/', views.seller_notifications, name='seller_notifications'),
]
