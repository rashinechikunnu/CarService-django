from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from accounts.permissions import admin_required, customer_required
from .models import Schedule
from .forms import ScheduleForm


# ─── ADMIN SCHEDULE MANAGEMENT ───────────────────────────────
@admin_required
def shedule_add(request):
    if request.method == 'POST':
        form = ScheduleForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Schedule slot added.")
            return redirect('schedule_views')
    else:
        form = ScheduleForm()
    return render(request, 'admin_page/shedule.html', {'shd': form})


@admin_required
def schedule_list(request):
    schedule_views = Schedule.objects.all()
    return render(request, 'admin_page/schedule_view.html', {'schedule_views': schedule_views})


@admin_required
def schedule_delete(request, pk):
    slot = get_object_or_404(Schedule, pk=pk)
    slot.delete()
    messages.success(request, "Schedule slot deleted.")
    return redirect('schedule_views')


# ─── CUSTOMER VIEW SCHEDULES ──────────────────────────────────
@customer_required
def schedule_time(request):
    """Show all available schedule slots for the customer to book."""
    schedule_list = Schedule.objects.filter(is_available=True).order_by('date', 'starting_time')
    return render(request, 'customer_page/schedule_time.html', {'schedule_time': schedule_list})
