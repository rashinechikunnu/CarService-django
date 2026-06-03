from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from .forms import LoginForms
from customers.forms import CustomerForms


def home(request):
    return render(request, "main_page.html")


def log_in(request):
    if request.method == "POST":
        user_name = request.POST.get('username')
        user_password = request.POST.get('userpassword')
        
        user_click = authenticate(request, username=user_name, password=user_password)
        
        if user_click is not None:
            login(request, user_click)

            if user_click.is_staff:
                return redirect('admin')
            
            elif user_click.is_customer:
                return redirect('customer_page')
            
            elif user_click.is_manager:
                return redirect('manager_page')
        else:
            messages.info(request, 'invalid username and password')
    return render(request, "login_page.html")


def log_out(request):
    logout(request)
    return redirect('logIN')


def customer_account_creation(request):
    form1 = LoginForms()
    form2 = CustomerForms()
    if request.method == 'POST':
        form1 = LoginForms(request.POST)
        form2 = CustomerForms(request.POST)
        if form1.is_valid() and form2.is_valid():
            user = form1.save(commit=False)
            user.is_customer = True
            user.save()
            profile = form2.save(commit=False)
            profile.user = user
            profile.save()
            messages.success(request, "Account created! Please log in.")
            return redirect('logIN')
        else:
            messages.error(request, "Please fix the errors below.")
    return render(request, 'main_page.html', {'form1': form1, 'form2': form2})
