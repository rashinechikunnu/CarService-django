from django import forms
from .models import Payment


def validate_integer(value):
    try:
        int(value)
    except ValueError:
        raise forms.ValidationError('This field must contain only digits.')


class PaymentForm(forms.ModelForm):
    card_number = forms.CharField(
        validators=[validate_integer],
        widget=forms.TextInput(attrs={
            'class': 'form-control', 'maxlength': '16',
            'placeholder': '16-digit card number'
        })
    )
    cvv = forms.CharField(
        validators=[validate_integer],
        widget=forms.TextInput(attrs={
            'class': 'form-control', 'maxlength': '3',
            'placeholder': 'CVV'
        })
    )
    expiry_date = forms.CharField(
        widget=forms.TextInput(attrs={
            'class': 'form-control', 'placeholder': 'MM/YYYY'
        })
    )

    class Meta:
        model = Payment
        fields = ('card_number', 'cvv', 'expiry_date')


# Alias for compatibility
paymentForms = PaymentForm
