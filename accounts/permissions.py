from functools import wraps
from django.shortcuts import redirect
from django.contrib import messages


def admin_required(view_func):
    """Only Django staff/superusers (admins) may access this view."""
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect('logIN')
        if not request.user.is_staff:
            messages.error(request, "Admin access required.")
            return redirect('logIN')
        return view_func(request, *args, **kwargs)
    return wrapper


def seller_required(view_func):
    """Only sellers / managers may access this view."""
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect('logIN')
        if not request.user.is_manager:
            messages.error(request, "Seller access required.")
            return redirect('logIN')
        return view_func(request, *args, **kwargs)
    return wrapper


def customer_required(view_func):
    """Only customers may access this view."""
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect('logIN')
        if not request.user.is_customer:
            messages.error(request, "Customer access required.")
            return redirect('logIN')
        return view_func(request, *args, **kwargs)
    return wrapper
