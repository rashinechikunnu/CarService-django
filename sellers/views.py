from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.utils import timezone

from accounts.permissions import seller_required, admin_required
from accounts.forms import LoginForms
from .models import manager_data
from work_management.models import WorkOrder
from notifications.models import Notification
from .forms import ManagerForms, WorkStatusUpdateForm, WorkRejectionForm
from .services import accept_work_order, reject_work_order


def _get_seller_or_404(request):
    """Helper: get the SellerProfile for the logged-in user."""
    try:
        return manager_data.objects.get(user=request.user)
    except manager_data.DoesNotExist:
        messages.error(request, "Seller profile not found. Please contact admin.")
        return None


# ─────────────────────────────────────────────
# SELLER DASHBOARD (Kanban-style by status)
# ─────────────────────────────────────────────
@seller_required
def manager_page(request):
    seller = _get_seller_or_404(request)
    if not seller:
        return redirect('logIN')

    # Only this seller's work orders — never expose other sellers' jobs
    base_qs = WorkOrder.objects.filter(
        Name_manager=seller
    ).select_related(
        'customer_booking_id__user',
        'customer_booking_id__schedule',
    ).order_by('-assigned_at')

    # Unread notifications
    unread_count = Notification.objects.filter(
        recipient=request.user, is_read=False
    ).count()

    context = {
        'seller': seller,
        'assigned_works': base_qs.filter(work_status=WorkOrder.ASSIGNED),
        'accepted_works': base_qs.filter(work_status=WorkOrder.ACCEPTED),
        'in_progress_works': base_qs.filter(work_status=WorkOrder.IN_PROGRESS),
        'completed_works': base_qs.filter(work_status=WorkOrder.COMPLETED),
        'rejected_works': base_qs.filter(work_status=WorkOrder.REJECTED),
        # Summary counts for the stat cards
        'count_assigned': base_qs.filter(work_status=WorkOrder.ASSIGNED).count(),
        'count_accepted': base_qs.filter(work_status=WorkOrder.ACCEPTED).count(),
        'count_in_progress': base_qs.filter(work_status=WorkOrder.IN_PROGRESS).count(),
        'count_completed': base_qs.filter(work_status=WorkOrder.COMPLETED).count(),
        'count_rejected': base_qs.filter(work_status=WorkOrder.REJECTED).count(),
        'unread_count': unread_count,
    }
    return render(request, 'manager_page/manager.html', context)


# ─────────────────────────────────────────────
# WORK ORDER DETAIL
# ─────────────────────────────────────────────
@seller_required
def seller_work_detail(request, pk):
    """Full detail view of a single work order — strictly ownership-checked."""
    seller = _get_seller_or_404(request)
    if not seller:
        return redirect('logIN')

    # get_object_or_404 with seller= ensures a seller CANNOT see another seller's work
    work = get_object_or_404(WorkOrder, pk=pk, Name_manager=seller)
    return render(request, 'manager_page/work_detail.html', {
        'work': work,
        'seller': seller,
    })


# ─────────────────────────────────────────────
# ACCEPT ASSIGNED WORK
# ─────────────────────────────────────────────
@seller_required
def seller_accept_work(request, pk):
    seller = _get_seller_or_404(request)
    if not seller:
        return redirect('logIN')

    work = get_object_or_404(
        WorkOrder, pk=pk, Name_manager=seller, work_status=WorkOrder.ASSIGNED
    )
    accept_work_order(work, seller)
    messages.success(request, "You have accepted this work order.")
    return redirect('manager_page')


# ─────────────────────────────────────────────
# REJECT ASSIGNED WORK (with reason)
# ─────────────────────────────────────────────
@seller_required
def seller_reject_work(request, pk):
    seller = _get_seller_or_404(request)
    if not seller:
        return redirect('logIN')

    work = get_object_or_404(
        WorkOrder, pk=pk, Name_manager=seller, work_status=WorkOrder.ASSIGNED
    )

    if request.method == 'POST':
        form = WorkRejectionForm(request.POST)
        if form.is_valid():
            reject_work_order(work, form.cleaned_data['rejection_reason'], seller)
            messages.warning(request, "Work order rejected.")
            return redirect('manager_page')
    else:
        form = WorkRejectionForm()

    return render(request, 'manager_page/reject_work.html', {
        'form': form,
        'work': work,
        'seller': seller,
    })


# ─────────────────────────────────────────────
# UPDATE WORK STATUS (accepted → in_progress → completed)
# ─────────────────────────────────────────────
@seller_required
def work_update(request, pk):
    seller = _get_seller_or_404(request)
    if not seller:
        return redirect('logIN')

    work = get_object_or_404(WorkOrder, pk=pk, Name_manager=seller)

    # Only allow updates if status is accepted or in_progress
    if work.work_status not in (WorkOrder.ACCEPTED, WorkOrder.IN_PROGRESS):
        messages.error(request, "This work order cannot be updated at its current status.")
        return redirect('manager_page')

    if request.method == 'POST':
        form = WorkStatusUpdateForm(request.POST, instance=work)
        if form.is_valid():
            updated_work = form.save(commit=False)
            # Set completed_at timestamp when marked complete
            if updated_work.work_status == WorkOrder.COMPLETED:
                updated_work.completed_at = timezone.now()
                updated_work.save()
                # Notify customer — payment due
                if work.customer_booking_id:
                    Notification.objects.create(
                        recipient=work.customer_booking_id.user.user,
                        message=(
                            f"Your vehicle service for '{work.customer_booking_id.car_name}' "
                            f"is now COMPLETE! "
                            f"Estimated cost: ₹{updated_work.estimate_cost or 'TBD'}. "
                            f"Please proceed to payment."
                        ),
                        notification_type='payment_due'
                    )
                messages.success(request, "Work order marked as completed!")
            else:
                updated_work.save()
                # Notify customer of status change
                if work.customer_booking_id:
                    Notification.objects.create(
                        recipient=work.customer_booking_id.user.user,
                        message=(
                            f"Update on your vehicle '{work.customer_booking_id.car_name}': "
                            f"Status changed to '{updated_work.get_work_status_display()}'."
                        ),
                        notification_type='status_update'
                    )
                messages.success(request, f"Status updated to '{updated_work.get_work_status_display()}'.")
            return redirect('manager_page')
        else:
            messages.error(request, "Please fix the errors below.")
    else:
        form = WorkStatusUpdateForm(instance=work)

    return render(request, 'manager_page/update_status.html', {
        'form': form,
        'work': work,
        'seller': seller,
    })


# ─────────────────────────────────────────────
# ADMIN-FACING SELLER MANAGEMENT
# ─────────────────────────────────────────────
@admin_required
def manager_create_page(request):
    mang1 = LoginForms()
    mang2 = ManagerForms()
    if request.method == 'POST':
        mang1 = LoginForms(request.POST)
        mang2 = ManagerForms(request.POST)
        if mang1.is_valid() and mang2.is_valid():
            user = mang1.save(commit=False)
            user.is_manager = True
            user.save()
            seller = mang2.save(commit=False)
            seller.user = user
            seller.save()
            messages.success(request, f"Seller '{user.username}' created successfully.")
            return redirect('list_of_manager')
        else:
            messages.error(request, "Please fix the errors below.")
    return render(request, 'admin_page/managers_create.html', {'mang1': mang1, 'mang2': mang2})


@admin_required
def list_managers(request):
    list_manager = manager_data.objects.select_related('user').all()
    return render(request, 'admin_page/list_manager.html', {'list_manager': list_manager})


@admin_required
def edit_manager(request, pk):
    edt = get_object_or_404(manager_data, pk=pk)
    if request.method == 'POST':
        frm = ManagerForms(request.POST, request.FILES, instance=edt)
        if frm.is_valid():
            frm.save()
            messages.success(request, "Seller updated successfully.")
            return redirect('list_of_manager')
    else:
        frm = ManagerForms(instance=edt)
    return render(request, 'admin_page/edit.html', {'frm': frm})


@admin_required
def deleted(request, pk):
    seller = get_object_or_404(manager_data, pk=pk)
    seller_name = seller.Name
    seller.delete()
    messages.success(request, f"Seller '{seller_name}' deleted.")
    return redirect('list_of_manager')


# ─────────────────────────────────────────────
# LEGACY VIEWS (kept for backward compat, redirect to new)
# ─────────────────────────────────────────────
@seller_required
def customer_booking_list(request):
    messages.info(request, "Booking approval is now handled by Admin. Showing your work orders.")
    return redirect('manager_page')


@seller_required
def creat_work_view(request):
    return redirect('manager_page')


@seller_required
def status_approved(request, pk):
    messages.info(request, "Booking approval is now handled by Admin.")
    return redirect('manager_page')


@seller_required
def status_reject(request, pk):
    messages.info(request, "Booking approval is now handled by Admin.")
    return redirect('manager_page')
