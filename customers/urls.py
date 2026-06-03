from django.urls import path
from . import views

urlpatterns = [
    # Customer view
    path('customer/', views.customer_page, name='customer_page'),

    # Admin managing customers
    path('admin/customers/', views.customer_data_list, name='list_of_customer'),
    path('admin/customers/delete/<pk>/', views.delete_customer_data, name='delete_customer_data'),
]
