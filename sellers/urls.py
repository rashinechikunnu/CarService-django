from django.urls import path
from . import views

urlpatterns = [
    # Seller views
    path('seller/', views.manager_page, name='manager_page'),
    path('seller/work/<pk>/', views.seller_work_detail, name='work_detail'),
    path('seller/work/<pk>/accept/', views.seller_accept_work, name='accept_work'),
    path('seller/work/<pk>/reject/', views.seller_reject_work, name='reject_work'),
    path('seller/work/<pk>/update/', views.work_update, name='update_work'),

    # Admin managing sellers
    path('admin/sellers/create/', views.manager_create_page, name='manager_creation'),
    path('admin/sellers/', views.list_managers, name='list_of_manager'),
    path('admin/sellers/edit/<pk>/', views.edit_manager, name='views_change'),
    path('admin/sellers/delete/<pk>/', views.deleted, name='delete_manager_data'),

    # Legacy redirects
    path('manager', views.manager_page, name='manager_page_legacy'),
    path('manager_views_customer_booking', views.customer_booking_list, name='m_v_customer_booking'),
    path('manager_approved/<pk>', views.status_approved, name='approved_manager'),
    path('manager_rejected/<pk>', views.status_reject, name='rejected_manager'),
    path('work_list', views.creat_work_view, name='work_list'),
]
