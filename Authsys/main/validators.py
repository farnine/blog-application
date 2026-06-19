from django.core.exceptions import ValidationError
from django.contrib.auth.models import User 
from django import forms 
import re
def validate_unique_email(value):
    if User.objects.filter(email=value).exists():
        raise forms.ValidationError("email is already used ")
    return value
    
def validate_unique_username(value):
    if User.objects.filter(username=value).exists():
        raise forms.ValidationError("Username is already given")
    return value


def custom_password_validators(value):
    if not re.search(r"[0-9]",value):
        raise ValidationError("Password must be contain at least on integer")
    if not re.search(r'[A-Z]',value):
        raise ValidationError("Password must contain a Capital latter ")
    if not re.search(r'[!@#$%^&*]',value):
        raise ValidationError("Password must contain one Special Character ")
    
    