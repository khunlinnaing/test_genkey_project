from django import forms

class LoginForm(forms.Form):
    identifier  = forms.CharField(
        label='Username or Email',
        widget=forms.TextInput(attrs={
            'class': 'w-full p-3 text-gray-700 bg-gray-50 rounded-lg border-2 border-gray-200 focus:outline-none focus:border-indigo-500 focus:ring-2 focus:ring-indigo-200 transition duration-300',
            'placeholder': 'Enter username or email',
        })
    )

    password = forms.CharField(widget=forms.PasswordInput(attrs={
            'class': 'w-full p-3 text-gray-700 bg-gray-50 rounded-lg border-2 border-gray-200 focus:outline-none focus:border-indigo-500 focus:ring-2 focus:ring-indigo-200 transition duration-300',
            'placeholder': 'Enter password',
        }))


# 