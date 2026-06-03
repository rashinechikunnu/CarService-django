from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from accounts.permissions import customer_required, admin_required
from .models import Customer_data
from notifications.models import Notification
from work_management.models import WorkOrder


@customer_required
def customer_page(request):
    try:
        customer = Customer_data.objects.get(user=request.user)
    except Customer_data.DoesNotExist:
        messages.warning(request, "Please complete your profile.")
        return redirect('logIN')

    # Unread notifications for this customer
    unread_count = Notification.objects.filter(
        recipient=request.user, is_read=False
    ).count()

    # Recent work orders
    recent_work = WorkOrder.objects.filter(
        customer_booking_id__user=customer
    ).select_related('Name_manager').order_by('-assigned_at')[:3]

    return render(request, 'customer_page/customer.html', {
        'customer': customer,
        'unread_count': unread_count,
        'recent_work': recent_work,
    })


# ─── ADMIN CUSTOMER MANAGEMENT ────────────────────────────────
@admin_required
def customer_data_list(request):
    custm_data_list = Customer_data.objects.select_related('user').all()
    return render(request, 'admin_page/customer_list.html', {'custm_data_list': custm_data_list})


@admin_required
def delete_customer_data(request, pk):
    customer = get_object_or_404(Customer_data, pk=pk)
    customer.delete()
    messages.success(request, "Customer deleted.")
    return redirect('list_of_customer')
