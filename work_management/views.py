from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.utils import timezone

from accounts.permissions import customer_required, admin_required
from customers.models import Customer_data
from schedules.models import Schedule
from notifications.models import Notification
from .models import customer_booking, WorkOrder
from .forms import Customer_booking_Forms, working_Forms


# ─── CUSTOMER BOOKING VIEWS ────────────────────────────────────
@customer_required
def booking_customer(request, pk):
    customer = get_object_or_404(Customer_data, user=request.user)
    schedule = get_object_or_404(Schedule, pk=pk)

    # Prevent duplicate booking for the same slot
    if customer_booking.objects.filter(user=customer, schedule=schedule).exists():
        messages.warning(request, "You have already booked this time slot.")
        return redirect('view_schedule')

    if request.method == 'POST':
        form = Customer_booking_Forms(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.user = customer
            booking.schedule = schedule
            booking.status = customer_booking.PENDING
            booking.save()
            messages.success(request, "Booking submitted successfully! Awaiting admin approval.")
            return redirect('booking_list')
    else:
        form = Customer_booking_Forms()

    return render(request, 'customer_page/c_booking.html', {
        'cust_booking': form,
        'schedule': schedule,
    })


@customer_required
def booking_views(request):
    """Customer sees their own booking history and statuses."""
    customer = get_object_or_404(Customer_data, user=request.user)
    booking_status = customer_booking.objects.filter(
        user=customer
    ).select_related('schedule').order_by('-created_at')
    return render(request, 'customer_page/booking_list.html', {
        'booking_status': booking_status
    })


@customer_required
def work_status(request):
    """Customer tracks their work orders through the 4-stage pipeline."""
    customer = get_object_or_404(Customer_data, user=request.user)
    status_work = WorkOrder.objects.filter(
        customer_booking_id__user=customer
    ).select_related(
        'Name_manager',
        'customer_booking_id',
        'customer_booking_id__schedule',
    ).order_by('-assigned_at')

    # Mark work_status notifications as read
    Notification.objects.filter(
        recipient=request.user,
        notification_type__in=['status_update', 'payment_due'],
        is_read=False
    ).update(is_read=True)

    return render(request, 'customer_page/work_status.html', {
        'status_work': status_work,
        'stage_map': {
            'assigned': 1,
            'accepted': 2,
            'in_progress': 3,
            'completed': 4,
            'rejected': 0,
        },
    })


# ─── ADMIN BOOKING MANAGEMENT ─────────────────────────────────
@admin_required
def view_all_bookings(request):
    """Admin sees ALL bookings and can approve / reject them."""
    status_filter = request.GET.get('status', '')
    bookings = customer_booking.objects.select_related(
        'user', 'schedule'
    ).order_by('-created_at')
    if status_filter in ('pending', 'approved', 'rejected'):
        bookings = bookings.filter(status=status_filter)
    return render(request, 'admin_page/all_bookings.html', {
        'bookings': bookings,
        'status_filter': status_filter,
    })


@admin_required
def approve_booking(request, pk):
    booking = get_object_or_404(customer_booking, pk=pk)
    booking.status = customer_booking.APPROVED
    booking.save()
    # Notify customer
    Notification.objects.create(
        recipient=booking.user.user,
        message=f"Your booking for '{booking.car_name}' on {booking.schedule.date} has been approved!",
        notification_type='booking_approved'
    )
    messages.success(request, "Booking approved.")
    return redirect('all_bookings')


@admin_required
def reject_booking(request, pk):
    booking = get_object_or_404(customer_booking, pk=pk)
    booking.status = customer_booking.REJECTED
    booking.save()
    Notification.objects.create(
        recipient=booking.user.user,
        message=f"Your booking for '{booking.car_name}' on {booking.schedule.date} was rejected. Please contact us.",
        notification_type='booking_rejected'
    )
    messages.warning(request, "Booking rejected.")
    return redirect('all_bookings')


# ─── ADMIN WORK ORDER MANAGEMENT ──────────────────────────────
@admin_required
def view_approved_customer(request):
    """
    Admin sees approved bookings that don't yet have a work order,
    so they can assign a seller.
    """
    approved = customer_booking.objects.filter(
        status=customer_booking.APPROVED
    ).select_related('user', 'schedule').order_by('-created_at')

    # Exclude bookings that already have a work order assigned
    already_assigned_ids = WorkOrder.objects.values_list(
        'customer_booking_id_id', flat=True
    )
    approve_customer = approved.exclude(id__in=already_assigned_ids)

    return render(request, 'admin_page/approved_customer.html', {
        'approve_customer': approve_customer
    })


@admin_required
def create_workers(request, pk):
    """Admin assigns a seller to an approved booking — creates a WorkOrder."""
    booking = get_object_or_404(customer_booking, pk=pk, status=customer_booking.APPROVED)

    if request.method == 'POST':
        form = working_Forms(request.POST)
        if form.is_valid():
            work_order = form.save(commit=False)
            work_order.customer_booking_id = booking
            work_order.work_status = WorkOrder.ASSIGNED
            work_order.save()

            # Notify the assigned seller
            Notification.objects.create(
                recipient=work_order.Name_manager.user,
                message=(
                    f"New work order assigned: {booking.car_name} | "
                    f"{work_order.get_service_type_display()} | "
                    f"Customer: {booking.user.Name}"
                ),
                notification_type='new_assignment'
            )
            messages.success(request, f"Work order created and assigned to {work_order.Name_manager.Name}.")
            return redirect('show_working')
        else:
            messages.error(request, "Please fix the errors below.")
    else:
        form = working_Forms()

    return render(request, 'admin_page/admin_create_work.html', {
        'work': form,
        'booking': booking,
    })


@admin_required
def working_status_show(request):
    """Admin view of all work orders with status filter."""
    status_filter = request.GET.get('status', '')
    work_orders = WorkOrder.objects.select_related(
        'Name_manager', 'customer_booking_id__user', 'customer_booking_id__schedule'
    ).order_by('-assigned_at')
    if status_filter:
        work_orders = work_orders.filter(work_status=status_filter)
    return render(request, 'admin_page/show_working_status.html', {
        'work_status': work_orders,
        'status_filter': status_filter,
        'status_choices': WorkOrder.STATUS_CHOICES,
    })
