from django import forms
from .models import User

class SignupForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['name', 'username', 'email', 'phone', 'state', 'country', 'password']
    
    confirm_password = forms.CharField(widget=forms.PasswordInput(), label='Confirm Password')
    
    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get("password")
        confirm_password = cleaned_data.get("confirm_password")
        
        if password != confirm_password:
            raise forms.ValidationError("Passwords do not match.")
        
        return cleaned_data
