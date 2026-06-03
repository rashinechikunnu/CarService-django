import json
from django.shortcuts import render
from django.db.models import Count, Q

from accounts.permissions import admin_required
from customers.models import Customer_data, Vehicle
from sellers.models import manager_data
from work_management.models import customer_booking, WorkOrder


@admin_required
def admin_page(request):
    # --- Booking stats (single query using aggregate) ---
    booking_stats = customer_booking.objects.aggregate(
        total=Count('id'),
        pending=Count('id', filter=Q(status='pending')),
        approved=Count('id', filter=Q(status='approved')),
        rejected=Count('id', filter=Q(status='rejected')),
    )

    # --- Work order stats ---
    work_stats = WorkOrder.objects.aggregate(
        total=Count('id'),
        assigned=Count('id', filter=Q(work_status='assigned')),
        accepted=Count('id', filter=Q(work_status='accepted')),
        in_progress=Count('id', filter=Q(work_status='in_progress')),
        completed=Count('id', filter=Q(work_status='completed')),
        rejected=Count('id', filter=Q(work_status='rejected')),
        pending_payment=Count('id', filter=Q(work_status='completed', payment_status='unpaid')),
    )

    # --- Chart data (JSON for Chart.js) ---
    booking_chart = json.dumps({
        'labels': ['Pending', 'Approved', 'Rejected'],
        'data': [
            booking_stats['pending'] or 0,
            booking_stats['approved'] or 0,
            booking_stats['rejected'] or 0,
        ],
        'colors': ['#ffc107', '#28a745', '#dc3545'],
    })

    work_chart = json.dumps({
        'labels': ['Assigned', 'Accepted', 'In Progress', 'Completed', 'Rejected'],
        'data': [
            work_stats['assigned'] or 0,
            work_stats['accepted'] or 0,
            work_stats['in_progress'] or 0,
            work_stats['completed'] or 0,
            work_stats['rejected'] or 0,
        ],
        'colors': ['#6c757d', '#17a2b8', '#fd7e14', '#28a745', '#dc3545'],
    })

    # --- Recent activity (optimised with select_related) ---
    recent_bookings = customer_booking.objects.select_related(
        'user', 'schedule'
    ).order_by('-created_at')[:6]

    recent_work_orders = WorkOrder.objects.select_related(
        'Name_manager', 'customer_booking_id__user'
    ).order_by('-assigned_at')[:6]

    context = {
        # Counts
        'total_customers': Customer_data.objects.count(),
        'total_sellers': manager_data.objects.count(),
        'total_vehicles': Vehicle.objects.count(),
        'total_bookings': booking_stats['total'] or 0,
        'pending_bookings': booking_stats['pending'] or 0,
        'approved_bookings': booking_stats['approved'] or 0,
        # Work stats
        'assigned_works': work_stats['assigned'] or 0,
        'accepted_works': work_stats['accepted'] or 0,
        'in_progress_works': work_stats['in_progress'] or 0,
        'completed_works': work_stats['completed'] or 0,
        'rejected_works': work_stats['rejected'] or 0,
        'pending_payments': work_stats['pending_payment'] or 0,
        # Charts
        'booking_chart': booking_chart,
        'work_chart': work_chart,
        # Recent activity
        'recent_bookings': recent_bookings,
        'recent_work_orders': recent_work_orders,
    }
    return render(request, 'admin_page/admin.html', context)
