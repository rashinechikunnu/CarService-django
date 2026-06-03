from django import forms
from .models import Feedback


class FeedbackForm(forms.ModelForm):
    class Meta:
        model = Feedback
        fields = ['text_me']
        widgets = {
            'text_me': forms.Textarea(attrs={
                'class': 'form-control', 'rows': 4,
                'placeholder': 'Tell us about your experience...'
            }),
        }


# Alias for compatibility
feedbackForms = FeedbackForm
