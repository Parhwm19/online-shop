from django import forms
from django.contrib.auth.forms import ReadOnlyPasswordHashField
from . models import MyUser
from django.core.exceptions import ValidationError


class UserCreationForm(forms.ModelForm):
    password = forms.CharField(
        label='Password',
        widget=forms.PasswordInput,
        min_length=8,
    )

    password2 = forms.CharField(
        label='Confirm Password',
        widget=forms.PasswordInput,
        min_length=8
    )

    class Meta:
        model = MyUser
        fields = (
            'full_name',
            'email',
            'phone_number',
        )

    def clean(self):
        cleaned_data = super().clean()

        password = cleaned_data.get('password')
        password2 = cleaned_data.get('password2')

        if password and password2 and password != password2:
            raise forms.ValidationError(
                'Passwords do not match'
            )
        return cleaned_data

    def save(self, commit=False):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data['password1'])
        if commit:
            user.save()
        return user

    def save(self, commit=False):
        user = super().save(commit=False)
        if commit:
            user.save()
        return user

class UserChangeForm(forms.ModelForm):
    password = ReadOnlyPasswordHashField(
        help_text='Click Here: <a href=\"../password/\"> For Change Password</a>')

    class Meta:
        model = MyUser
        fields = (
            'full_name',
            'email',
            'password',
        )

class UserRegisterForm(forms.Form):
    full_name = forms.CharField(
        label='Full_Name',
        max_length=20,
    )
    email = forms.EmailField(
        label='Email',
        max_length=40,
    )
    phone = forms.CharField(
        label='Phone',
        max_length=11,
    )
    password = forms.CharField(
        label='Password',
        min_length=8,
        widget=forms.PasswordInput,
    )
    password2 = forms.CharField(
        label='Confirm Password',
        min_length=8,
        widget=forms.PasswordInput,
    )

    def clean_phone_number(self):
        phone = self.cleaned_data['phone_number']
        user = MyUser.objects.filter(phone_number=phone).exists()
        if user:
            raise ValidationError('This Phone Number Already Exists..!')
        return phone

    def clean_email(self):
        email = self.cleaned_data['email']
        user = MyUser.objects.filter(email=email).exists()
        if user:
            raise ValidationError('This Email Already Exists..!')

class VerifyCodeForm(forms.Form):
    code = forms.IntegerField(
        label='Enter Code'
    )

class UserLoginForm(forms.Form):
    phone = forms.CharField()
    password = forms.CharField(
        label='Password',
        widget=forms.PasswordInput,
    )