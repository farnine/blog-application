from django import forms 
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from .validators import validate_unique_email,validate_unique_username,custom_password_validators 
from django.contrib.auth.password_validation import validate_password
from django.contrib.auth.forms import AuthenticationForm
from .models import Post,Comment,Catagory
# from .models import Post,Comment
class RegisterForm(forms.ModelForm):
    username = forms.CharField(
        max_length=150,
       
        validators=[validate_unique_username],
        widget=forms.TextInput(attrs={"placeholder": "username"}),
    )
    email = forms.EmailField(

        validators=[validate_unique_email],
        widget=forms.EmailInput(attrs={"placeholder": "abc@gmail.com"}),
    )
    password = forms.CharField(
        validators=[custom_password_validators],
        widget=forms.PasswordInput(attrs={"placeholder": "Enter password"}),
    )
    confirm_password = forms.CharField(
        widget=forms.PasswordInput(attrs={"placeholder": "Re-Enter password"}),
        label="Confirm Password: ",
    )
    class Meta:
        model = User
        fields = ["first_name", "last_name", "username", "email", "password"]
        widgets = {
            "first_name": forms.TextInput(attrs={"placeholder": "First name"}),
            "last_name": forms.TextInput(attrs={"placeholder": "Last name"}),
        }

    def clean(self):
        cleaned_data=super().clean()
        pwd=cleaned_data.get("password")
        cpwd=cleaned_data.get("confirm_password")
        
        if pwd:
            try:
                validate_password(pwd)
            except ValidationError as e:
                raise forms.ValidationError(e.messages)

        if pwd!=cpwd:
            raise forms.ValidationError("password must be same!!!")

        return cleaned_data

    # def save(self, commit=True):
    #     user = super().save(commit=False)
    #     user.set_password(self.cleaned_data["password"])
    #     if commit:
    #         user.save()
    #     return user

class Loginform(AuthenticationForm):
    username=forms.CharField(widget=forms.TextInput(attrs={
        "placeholder":"Username"
    }))
    password=forms.CharField(widget=forms.PasswordInput(attrs={
        "placeholder":"Enter Password"
    }))

  

# class PostForm(forms.ModelForm):
#     class Meta:
#         model=Post
#         fields=["title","author","content","status","create_at","updated_at"]


# class CommentForm(forms.ModelForm):
#     class Meta:
#         model=Comment
#         fields=["post","user","text","created_at",]



class PostForm(forms.ModelForm):
    class Meta:
        model=Post
        fields=["title","content","status","catagories"]
        widgets = {
            'catagories': forms.CheckboxSelectMultiple(attrs={'class': 'checkbox-list'})
        }


class CommentForm(forms.ModelForm):
    class Meta:
        model=Comment
        fields=["text"]

        widgets={
            "text":forms.TextInput(attrs={
                "placeholder":" Write comment....",
                # "class":"btn secondary"
            })
        }
        labels={
            "text":"Comment"
        }


# comment is not working we need to fix them they are happening to submit all comments at a time we need to fix the things 