from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from accounts.permissions import customer_required, admin_required
from customers.models import Customer_data
from .models import Feedback
from .forms import FeedbackForm


@customer_required
def feedback_customer(request):
    customer = get_object_or_404(Customer_data, user=request.user)
    if request.method == 'POST':
        form = FeedbackForm(request.POST)
        if form.is_valid():
            obj = form.save(commit=False)
            obj.user = customer
            obj.save()
            messages.success(request, "Feedback submitted. Thank you!")
            return redirect('feedback_views')
    else:
        form = FeedbackForm()
    return render(request, 'customer_page/feedback.html', {'feed_back': form})


@customer_required
def feedback_view(request):
    customer = get_object_or_404(Customer_data, user=request.user)
    feed_view = Feedback.objects.filter(user=customer).order_by('-date')
    return render(request, 'customer_page/feedback_views.html', {'feed_view': feed_view})


@admin_required
def feedback_customer_admin(request):
    fdb_list = Feedback.objects.select_related('user').all()
    return render(request, 'admin_page/feedback_customer.html', {'fdb_customer': fdb_list})


@admin_required
def replay_cunstomer(request, pk):
    rply = get_object_or_404(Feedback, pk=pk)
    if request.method == 'POST':
        reply_text = request.POST.get('replaaay', '').strip()
        if reply_text:
            rply.replay = reply_text
            rply.save()
            messages.success(request, "Reply sent.")
            return redirect('customer_feedback')
        messages.error(request, "Reply cannot be empty.")
    return render(request, 'admin_page/customer_replay.html', {'rply': rply})
