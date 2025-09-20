from datetime import date
from dateutil.relativedelta import relativedelta
from django import forms
from .models import *
from django.utils import timezone

class CustomerForm(forms.ModelForm):
    subscriptions = forms.ChoiceField(
        choices=list(SUBSCRIPTIONS.items()),
        widget=forms.Select(attrs={'class': 'form-control'})
    )
    class Meta:
        model = Customer
        fields = ['name', 'phone', 'company', 'subscriptions','start_date', 'end_date']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'phone': forms.TextInput(attrs={'class': 'form-control'}),
            'company': forms.TextInput(attrs={'class': 'form-control'}),
            'start_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'end_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date', 'readonly': True}),
        }
        
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        today = timezone.localdate()
        next_month = today + relativedelta(months=1)
        self.fields['start_date'].initial = today
        self.fields['end_date'].initial = next_month

    def clean_end_date(self):
        end_date = self.cleaned_data.get('end_date')
        if end_date and end_date <= timezone.localdate():
            raise forms.ValidationError("End date cannot be in the past.")
        return end_date

    def clean(self):
        cleaned_data = super().clean()
        start_date = cleaned_data.get('start_date')
        end_date = cleaned_data.get('end_date')

        if not start_date and not end_date:
            raise forms.ValidationError("At least one of Start Date or End Date must be provided.")
        return cleaned_data

class EditCustomerForm(CustomerForm):
    pass

class GenerateKeyForm(forms.ModelForm):
    class Meta:
        model = GenerateKey
        fields = ['user', 'customer', 'own_key', 'start_date', 'end_date']
        widgets = {
            'user': forms.Select(attrs={'class': 'form-select'}),
            'customer': forms.Select(attrs={'class': 'form-select'}),
            'own_key': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
            'start_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'end_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
        }

    # def __init__(self, *args, **kwargs):
    #     super().__init__(*args, **kwargs)
        # today = timezone.localdate()
        # tomorrow = today + timedelta(days=1)
        # self.fields['start_date'].initial = today
        # self.fields['end_date'].initial = tomorrow

    def clean(self):
        cleaned_data = super().clean()
        start_date = cleaned_data.get('start_date')
        end_date = cleaned_data.get('end_date')

        if not start_date and not end_date:
            raise forms.ValidationError("At least one of Start Date or End Date must be provided.")
        return cleaned_data
