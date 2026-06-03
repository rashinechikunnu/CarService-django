from django import forms
from .models import manager_data
from work_management.models import WorkOrder


class ManagerForms(forms.ModelForm):
    class Meta:
        model = manager_data
        fields = '__all__'
        exclude = ('user',)
        widgets = {
            'Name': forms.TextInput(attrs={'class': 'form-control'}),
            'employee_no': forms.TextInput(attrs={'class': 'form-control'}),
            'contact': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'specialization': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'E.g. Engine, Brakes'}),
        }


class WorkStatusUpdateForm(forms.ModelForm):
    """Seller updates work_status and estimate_cost only."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Limit status choices based on current status
        instance = kwargs.get('instance')
        if instance:
            if instance.work_status == WorkOrder.ACCEPTED:
                self.fields['work_status'].choices = [
                    (WorkOrder.IN_PROGRESS, 'In Progress'),
                    (WorkOrder.COMPLETED, 'Completed'),
                ]
            elif instance.work_status == WorkOrder.IN_PROGRESS:
                self.fields['work_status'].choices = [
                    (WorkOrder.IN_PROGRESS, 'In Progress'),
                    (WorkOrder.COMPLETED, 'Completed'),
                ]

    class Meta:
        model = WorkOrder
        fields = ('work_status', 'estimate_cost')
        widgets = {
            'work_status': forms.Select(attrs={'class': 'form-control'}),
            'estimate_cost': forms.NumberInput(attrs={
                'class': 'form-control', 'placeholder': 'Estimated cost in ₹',
                'step': '0.01'
            }),
        }
        labels = {
            'work_status': 'Update Status',
            'estimate_cost': 'Estimated Cost (₹)',
        }


# Alias for backward compatibility with old import in templates/views
update_working_Forms = WorkStatusUpdateForm


class WorkRejectionForm(forms.Form):
    rejection_reason = forms.CharField(
        label='Reason for Rejection',
        widget=forms.Textarea(attrs={
            'class': 'form-control', 'rows': 4,
            'placeholder': 'Explain why you are rejecting this work order...'
        }),
        min_length=10,
        error_messages={'min_length': 'Please provide at least 10 characters.'}
    )
