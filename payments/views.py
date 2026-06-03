from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from accounts.permissions import customer_required
from customers.models import Customer_data
from work_management.models import WorkOrder
from .forms import PaymentForm


@customer_required
def payment(request, pk):
    work_order = get_object_or_404(
        WorkOrder, pk=pk,
        work_status=WorkOrder.COMPLETED,
        payment_status='unpaid'
    )
    # Security: ensure this belongs to the current customer
    customer = get_object_or_404(Customer_data, user=request.user)
    if work_order.customer_booking_id and work_order.customer_booking_id.user != customer:
        messages.error(request, "Unauthorized.")
        return redirect('work_status_view')

    if request.method == 'POST':
        form = PaymentForm(request.POST)
        if form.is_valid():
            pay = form.save(commit=False)
            pay.work = work_order
            pay.amount = work_order.estimate_cost
            pay.save()
            work_order.payment_status = 'paid'
            work_order.save()
            messages.success(request, "Payment successful! Thank you.")
            return redirect('work_status_view')
        else:
            messages.error(request, "Payment failed. Please check your card details.")
    else:
        form = PaymentForm()

    return render(request, 'customer_page/payment.html', {
        'payform': form,
        'work_order': work_order,
    })
