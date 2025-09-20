from django import forms
from ..models import ContactMessage

class ContactMessageForm(forms.ModelForm):
    phone = forms.IntegerField(
        required=False,
        widget=forms.TextInput(attrs={'class': 'form-control form-control-lg', 'maxlength':11, 'minlenghth': 10})
    )
    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'phone', 'message']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control form-control-lg'}),
            'email': forms.EmailInput(attrs={'class': 'form-control form-control-lg'}),
            'message': forms.Textarea(attrs={'class': 'form-control form-control-lg', 'rows': 5}),
        }
