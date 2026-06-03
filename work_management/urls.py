from django.urls import path
from . import views

urlpatterns = [
    # Customer Bookings
    path('customer/book/<pk>/', views.booking_customer, name='customers_booking'),
    path('customer/bookings/', views.booking_views, name='booking_list'),
    path('customer/work-status/', views.work_status, name='work_status_view'),

    # Admin Bookings
    path('admin/bookings/', views.view_all_bookings, name='all_bookings'),
    path('admin/bookings/approve/<pk>/', views.approve_booking, name='approve_booking'),
    path('admin/bookings/reject/<pk>/', views.reject_booking, name='reject_booking'),

    # Admin Work Orders
    path('admin/work/', views.working_status_show, name='show_working'),
    path('admin/work/create/', views.view_approved_customer, name='apporved_customers'),
    path('admin/work/assign/<pk>/', views.create_workers, name='admin_add_managers_for_working'),
]
