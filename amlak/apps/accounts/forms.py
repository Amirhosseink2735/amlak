from django import forms
from .models import Customuser
from django.contrib.auth.forms import ReadOnlyPasswordHashField
from django.core.exceptions import ValidationError
from django.forms import ModelForm


#ایجاد فرم برای زمانی ک کاربر مسخوایم درج کنیم
class UsercreationsForm(forms.ModelForm):
    password1=forms.CharField(label="رمز عبور",error_messages={"required":'رمز عبور را وارد کنید'},widget=forms.PasswordInput())
    password2=forms.CharField(label="تکرار رمز عبور",error_messages={"required":'رمز عبور را وارد کنید'},widget=forms.PasswordInput())
    class Meta:
        model=Customuser
        fields=["mobile_number","name","family","is_active","is_admin","gender"]
        
    def clean_password1(self):
        pass1=self.cleaned_data["password1"]
        pass2=self.cleaned_data["password2"]
        if pass1 and pass2 and pass1!=pass2:
            raise ValidationError("رمز و تکرار ان یکی نمیباشد")

    def save(self,commit=True):
        user=super().save(commit=False)
        user.set_password(self.cleaned_data["password2"])
        if commit:
            user.save()
        return user

#ایجاد فرم برای زمانی ک میخواهیم کاربری را ببینیم و تغییر بدیم 

class UserchangeForm(forms.ModelForm):
    password=ReadOnlyPasswordHashField()
    class Meta:
        model=Customuser
        fields=["mobile_number","password","email","name","family","gender","is_active","is_admin"]
        
        









