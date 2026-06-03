from django.shortcuts import render
from accounts.permissions import customer_required, seller_required
from .models import Notification


@customer_required
def customer_notifications(request):
    notifications = Notification.objects.filter(
        recipient=request.user
    ).order_by('-created_at')
    notifications.filter(is_read=False).update(is_read=True)
    return render(request, 'customer_page/notifications.html', {
        'notifications': notifications
    })


@seller_required
def seller_notifications(request):
    notifications = Notification.objects.filter(
        recipient=request.user
    ).order_by('-created_at')
    # Mark all as read on viewing
    notifications.filter(is_read=False).update(is_read=True)
    return render(request, 'manager_page/notifications.html', {
        'notifications': notifications
    })
