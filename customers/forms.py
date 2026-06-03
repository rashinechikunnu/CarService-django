from django import forms
from .models import Customer_data, Vehicle


class CustomerForms(forms.ModelForm):
    class Meta:
        model = Customer_data
        fields = '__all__'
        exclude = ('user',)
        widgets = {
            'Name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Full Name'}),
            'phone_number': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '10-digit mobile'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Email'}),
            'license_no': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'License Number'}),
        }


class VehicleForm(forms.ModelForm):
    class Meta:
        model = Vehicle
        fields = ('car_name', 'number_plate', 'vehicle_type')
        widgets = {
            'car_name': forms.TextInput(attrs={'class': 'form-control'}),
            'number_plate': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. KA01AB1234'}),
            'vehicle_type': forms.Select(attrs={'class': 'form-control'}),
        }
