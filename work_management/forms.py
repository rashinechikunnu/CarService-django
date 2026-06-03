from django import forms
from .models import customer_booking, WorkOrder


class Customer_booking_Forms(forms.ModelForm):
    class Meta:
        model = customer_booking
        fields = ('car_name', 'number_plate')
        widgets = {
            'car_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Car Name / Model'}),
            'number_plate': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Number Plate'}),
        }


class WorkOrderForm(forms.ModelForm):
    """Used by Admin when assigning a seller to an approved booking."""
    class Meta:
        model = WorkOrder
        fields = ('Name_manager', 'service_type', 'vehicle', 'complaint_description')
        widgets = {
            'Name_manager': forms.Select(attrs={'class': 'form-control'}),
            'service_type': forms.Select(attrs={'class': 'form-control'}),
            'vehicle': forms.Select(attrs={'class': 'form-control'}),
            'complaint_description': forms.Textarea(attrs={
                'class': 'form-control', 'rows': 3,
                'placeholder': 'Describe the issue / service required...'
            }),
        }
        labels = {
            'Name_manager': 'Assign Seller',
            'service_type': 'Service Type',
            'vehicle': 'Vehicle Type',
            'complaint_description': 'Issue Description',
        }


# Alias for compatibility with admin views
working_Forms = WorkOrderForm
