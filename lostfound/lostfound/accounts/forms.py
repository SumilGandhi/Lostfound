from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError

User = get_user_model()


class SignUpForm(UserCreationForm):
    email = forms.EmailField(required=True, help_text='Use your university email (must end with @klh.edu.in)')

    class Meta:
        model = User
        fields = ('email', 'password1', 'password2')

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if not email:
            raise ValidationError('Email is required')
        domain = email.split('@')[-1].lower()
        if domain != 'klh.edu.in':
            raise ValidationError('Please register with your university email (@klh.edu.in)')
        return email

    def save(self, commit=True):
        user = super().save(commit=False)
        # Use email as username for simplicity
        user.username = self.cleaned_data['email']
        user.email = self.cleaned_data['email']
        if commit:
            user.save()
        return user
