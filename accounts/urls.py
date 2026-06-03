from django.urls import path
from . import views

urlpatterns = [
    path('', views.customer_account_creation, name=''),
    path('login', views.log_in, name='logIN'),
    path('log_out', views.log_out, name='log_out'),
]
