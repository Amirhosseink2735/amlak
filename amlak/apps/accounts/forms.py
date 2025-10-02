from django import forms
from .models import Customuser
from django.contrib.auth.forms import ReadOnlyPasswordHashField
from django.core.exceptions import ValidationError
from django.forms import ModelForm
#-------------------------------------------------------------------------------

#ایجاد فرم برای زمانی ک کاربر مسخوایم درج کنیم
class UsercreationsForm(forms.ModelForm):
    password1=forms.CharField(label="رمز عبور",error_messages={"required":'رمز عبور را وارد کنید'},widget=forms.PasswordInput())
    password2=forms.CharField(label="تکرار رمز عبور",error_messages={"required":'تکرار رمز عبور را وارد کنید '},widget=forms.PasswordInput())
    class Meta:
        model=Customuser
        fields=["mobile_number","name","family","is_active","is_admin","gender"]
        
    def clean_password1(self):
        pass1=self.cleaned_data["password1"]
        pass2=self.cleaned_data["password2"]
        if pass1 and pass2 and pass1!=pass2:
            raise ValidationError("رمز و تکرار ان یکی نمیباشد")
        return pass1

    def save(self,commit=True):
        user=super().save(commit=False)
        user.set_password(self.cleaned_data["password2"])
        if commit:
            user.save()
        return user
#-------------------------------------------------------------------------------
#ایجاد فرم برای زمانی ک میخواهیم کاربری را ببینیم و تغییر بدیم 

class UserchangeForm(forms.ModelForm):
    password=ReadOnlyPasswordHashField()
    class Meta:
        model=Customuser
        fields=["mobile_number","password","email","name","family","gender","is_active","is_admin"]
        
 #-------------------------------------------------------------------------------       

#فرم برای چک کردن کاربر
class CheckUserForm(forms.Form):
    mobile_number=forms.CharField(label="",error_messages={"required":"این فیلد اجباریست"},widget=forms.TextInput(attrs={"class":"block mt-3 p-3 placeholder:text-Dark-60 text-base w-full bg-Dark-10 h-12 appearance-none font-IRANYekan-Light rounded-xl","placeholder":"شماره تلفن","id":"phone-number"}))
 
 
 #-------------------------------------------------------------------------------   

#فرم برای ثبت نام کاربر 
class RegisterForm(forms.Form):
    mobile_number=forms.CharField(label="",error_messages={"required":"لطفا شماره موبایل را وارد کنید "},
                                  widget=forms.TextInput(attrs={"class":"text-white placeholder:text-Dark-60 w-full font-IRANYekan-Light text-sm md:text-base outline-none",
                                                                "placeholder":"شماره موبایل ","id":"username-input"}))

    password1=forms.CharField(label="",
                                  widget=forms.PasswordInput(attrs={"class":"text-white placeholder:text-Dark-60 w-full font-IRANYekan-Light text-sm md:text-base outline-none",
                                                                "placeholder":"رمز عبور","id":"password-input"}))
    
    password2=forms.CharField(label="",widget=forms.PasswordInput(attrs={"class":"text-white placeholder:text-Dark-60 w-full font-IRANYekan-Light text-sm md:text-base outline-none",
                                                                "placeholder":"تکرار رمز عبور ","id":"password-input2"}))
    
    def clean_password1(self):
        pass1=self.cleaned_data.get("password1")
        pass2=self.cleaned_data.get("password2")
        if pass1 and pass2 and pass1!=pass2:
            raise ValidationError("رمز عبور و تکرار ان یکسان نیست ")
        return pass1
    def save(self,commit=True):
        user=super().save(commit=False)
        user.set_password(self.cleaned_data["password2"])
        if commit:
            user.save()
            return user

#-------------------------------------------------------------------------------


class LoginUserForm(forms.Form):
    
    mobile_number=forms.CharField(label="",error_messages={"required":"لطفا شماره موبایل را وارد کنید "},
                                  widget=forms.TextInput(attrs={"class":"text-white placeholder:text-Dark-60 w-full font-IRANYekan-Light text-sm md:text-base outline-none",
                                                                "placeholder":"شماره موبایل ","id":"username-input"}))

    password1=forms.CharField(label="",
                                  widget=forms.PasswordInput(attrs={"class":"text-white placeholder:text-Dark-60 w-full font-IRANYekan-Light text-sm md:text-base outline-none",
                                                                "placeholder":"رمز عبور","id":"password-input"}))
    
    
#-------------------------------------------------------------------------------


class ForgotPaawordForm(forms.Form):
    mobile_number=forms.CharField(label="",error_messages={"required":"این فیلد اجباریست"},widget=forms.TextInput(attrs={"class":"block mt-3 p-3 placeholder:text-Dark-60 text-base w-full bg-Dark-10 h-12 appearance-none font-IRANYekan-Light rounded-xl","placeholder":"شماره تلفن","id":"phone-number"}))
 
#-------------------------------------------------------------------------------


class VerifyUserForm(forms.Form):
    active_code=forms.CharField(label="",error_messages={"required":"این فیلد اجباریست"},widget=forms.TextInput(attrs={"class":"block mt-3 p-3 placeholder:text-Dark-60 text-base w-full bg-Dark-10 h-12 appearance-none font-IRANYekan-Light rounded-xl","placeholder":"کد فعالسازی ","id":"phone-number"}))
 
 
 #--------------------------------------------------------------------------------
 
class ChangePasswordForm(forms.Form):
    
    password1=forms.CharField(label="",error_messages={"required":"این فیلد اجباریست"},widget=forms.PasswordInput(attrs={"id":"new-password","placeholder":"رمزعبور جدید",
                                                                                                                         "class":"text-sm md:text-base h-14 sm:h-15 md:h-16 lg:h-17 bg-Dark-10 rounded-xl px-5 py-4 font-IRANYekan-Light"}))
    password2=forms.CharField(label="",error_messages={"required":"این فیلد اجباریست"},widget=forms.PasswordInput(attrs={"placeholder":"تکرار رمزعبور جدید",
                                                                                                                         "class":"text-sm md:text-base h-14 sm:h-15 md:h-16 lg:h-17 bg-Dark-10 rounded-xl px-5 py-4 font-IRANYekan-Light"}))

  
        
        
        