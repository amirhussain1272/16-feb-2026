from django import forms
from account.models import CustomUser

class loginForm(forms.ModelForm):
    class Meta:
        model=CustomUser
        fields='__all__'