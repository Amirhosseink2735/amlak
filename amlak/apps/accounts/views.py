from django.shortcuts import render,redirect,get_object_or_404
from apps.accounts.models import Customuser
from django.views import View
from .forms import CheckUserForm,RegisterForm,LoginUserForm
from django.contrib import messages
from utils import create_random_code
from django.contrib.auth import login,logout,authenticate
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Q
from django.contrib.auth.hashers import check_password
    
#----------------------------------------------------------------  
#کلاسی ک چک میکند کاربر قبلا ثبت نام گرده یا خیر 
class CheckUser(View):
    def dispatch(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            return redirect("main:index")
        return super().dispatch(request, *args, **kwargs)
    
    def get(self,request):
        form=CheckUserForm()
        return render(request,"accounts/check_user.html",{"form":form})

    def post(self,request):
        form=CheckUserForm(request.POST)
        if form.is_valid():
            cd=form.cleaned_data
            
            user_exsist=Customuser.objects.filter(mobile_number=cd["mobile_number"]).exists()

            if user_exsist== True:
                request.session["user_session"]={
                    "mobile_number":cd["mobile_number"],
                }
                messages.success(request,"لطفا وارد شوید ","success")
                return redirect("accounts:login")
            else:
                messages.error(request,"کاربری با این شماره تلفن پیدا نشد لطفا ثبت نام بکنید ","danger")
                return redirect("accounts:register")

    
#----------------------------------------------------------------  
            
#کلاسی برای ثبت نام کاربر 
class RegisterUser(View):
    def dispatch(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            return redirect("main:index")
        return super().dispatch(request, *args, **kwargs)
    
    def get(self,request):
        form=RegisterForm()
        return render(request,"accounts/register.html",{"form":form})
    
    def post(self,request):
        form=RegisterForm(request.POST)
        if form.is_valid():
            cd=form.cleaned_data

            if cd["password1"]==cd["password2"]:
                user=Customuser.objects.create_user(
                    mobile_number=cd["mobile_number"],
                    password=cd["password1"],
                    
                    is_active=True,
                )
                
                messages.success(request,"ثبت نام با موفقیت انجام شد ","success")
                return redirect("accounts:login")
            else:
                messages.error(request,"رمز عبور با تکرار ان یکی نیست ","danger")
                return redirect("accounts:register")
        else:    
            messages.error(request,"فرم معتبر نیست ","danger")
            return redirect("accounts:register")
    
    
#----------------------------------------------------------------                  
     
#کلاس برای ورود کاربر
class LoginUser(View):
    def dispatch(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            return redirect("main:index")
        return super().dispatch(request, *args, **kwargs)
    
    def get(self,request):
        
        form=LoginUserForm()
        
        return render(request,"accounts/login.html",{"form":form})     
     
    def post(self,request):
        form=LoginUserForm(request.POST)
        if form.is_valid():
            cd=form.cleaned_data

            user=authenticate(username=cd["mobile_number"],password=cd["password1"])

            if user:
                next_url=request.GET.get("next")
                login(request,user)    
                if next_url:
                    messages.success(request,"با موفقیت وارد شدید ","success")
                    return redirect(next_url)
                else:
                    messages.success(request,"با موفقیت وارد شدید ","success")
                    return redirect("main:index")
            else:
                messages.error(request,"رمز عبور یا شماره موبایل اشتباه است ","danger")
                return redirect("main:index")        
        else:
            messages.error(request,"فرم نامعتبر است ","danger")
            return redirect("main:index")           
            
    
#----------------------------------------------------------------  

#تابعی که باعث  خروج کابر میشه 

def logout_user(request):
    logout(request)
    messages.error(request,"خارج شدید !!!","danger")
    return redirect("main:index")


    
#----------------------------------------------------------------  
     
     
     
     
            
    