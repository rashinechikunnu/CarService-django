from django.urls import path
from . import views

urlpatterns = [
    path('customer/feedback/', views.feedback_customer, name='feedback'),
    path('customer/feedback/history/', views.feedback_view, name='feedback_views'),
    path('admin/feedback/', views.feedback_customer_admin, name='customer_feedback'),
    path('admin/feedback/reply/<pk>/', views.replay_cunstomer, name='replay_customer'),
]
