from django.urls import path
from . import views

urlpatterns = [
    path('admin/schedules/add/', views.shedule_add, name='customer_schedule'),
    path('admin/schedules/', views.schedule_list, name='schedule_views'),
    path('admin/schedules/delete/<pk>/', views.schedule_delete, name='schedule_delete'),
    path('customer/schedule/', views.schedule_time, name='view_schedule'),
]
