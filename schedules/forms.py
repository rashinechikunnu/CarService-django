from django import forms
from .models import Schedule


class dateinput(forms.DateInput):
    input_type = 'date'


class timeinput(forms.TimeInput):
    input_type = 'time'


class ScheduleForm(forms.ModelForm):
    date = forms.DateField(widget=dateinput(attrs={'class': 'form-control'}))
    starting_time = forms.TimeField(widget=timeinput(attrs={'class': 'form-control'}))
    ending_time = forms.TimeField(widget=timeinput(attrs={'class': 'form-control'}))

    class Meta:
        model = Schedule
        fields = ('date', 'starting_time', 'ending_time', 'is_available')
        widgets = {
            'is_available': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }
