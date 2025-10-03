from django.shortcuts import render,get_object_or_404,redirect
from django.views import View
from django.db.models import Q
from .models import City,Homes,HomeGroup
from .forms import AboutForm
from .models import About 
from django.contrib import messages

#-------------------------------------------------------------


#تابع برای نشان دادن شهر ها در صفحهی اصلی 

def show_city(request):
    
    citys=City.objects.filter(Q(is_active=True)).order_by("-register_date")[:8]
    context={
        "citys":citys,
    }
    
    return render(request,"homes/show_city.html",context)



#-------------------------------------------------------------

#کلاس برای نشان دادن خانهی یک شهر 
class  Display_City_Listing(View):
    def get(self,request,slug):
        city=get_object_or_404(City,slug=slug)
        
        homes=Homes.objects.filter(Q(is_active=True) & Q(city=city))
        context={
            "homes":homes,
        }
        
        
        return render(request,"homes/display_city_listing.html",context)



#-------------------------------------------------------------
from decimal import Decimal
class Listing_Detail(View):
    def get(self,request,slug):
        home=get_object_or_404(Homes,slug=slug)
        features=home.homes_feature.all()
        gallery_images=home.gallery_images.all()[:1]
        #پیش پرداخت
        down_payment=home.price*Decimal("0.2")
        tax=home.price*Decimal("0.01")
        p=0
        if home.deale_type=="اجاره" or home.deale_type== "رهن" or home.deale_type=="سایر" :
            p=1
        
        #هزینه حقوقی
        legal_fees=home.price*Decimal("0.005")
        #هزینه بیمه 
        insurance_cost=home.price*Decimal("0.005")
        #شارز ساختمان 
        charge=home.price*Decimal("0.0001")
        #وام مسکن
        loan=home.price*Decimal("0.8")
        
        initial_dict={
            "home":home.name,
        }
        
        form=AboutForm(initial=initial_dict)
        request.session["home"]={
            "home_slug":home.slug,
        }
        
        context={
            "home":home,
            "features":features,
            "gallery_images":gallery_images,
            "down_payment":down_payment,
            "tax":tax,
            "p":p,
            "legal_fees":legal_fees,
            "insurance_cost":insurance_cost,
            "charge":charge,
            "loan":loan,
            "form":form,
        }
        

        return render(request,"homes/listing_detail.html",context)
    
    
    
    def post(self,request,slug):
        form=AboutForm(request.POST)
        home_session=request.session["home"]
        slug=home_session["home_slug"]
        home=get_object_or_404(Homes,slug=slug)
        
        if form.is_valid():
            cd=form.cleaned_data
            about=About.objects.create(
                name=cd["name"],
                family=cd["family"],
                mobile_number=cd["mobile_number"],
                message=cd["message"],
                email=cd["email"],
                home=home,
            )
            
            
            messages.success(request,"پیام شما با موفقیت ثبت شد ","success")
            return redirect("homes:listing_detail",slug=slug)
        else:
            print(form.errors)
            messages.error(request,"خطا پیش امد","danger")
            return redirect("homes:listing_detail",slug=slug)
            

#-------------------------------------------------------------

#کلاس برای انهایی ک ویزه هستند
def special_home(request):
    homes=Homes.objects.filter(Q(is_active=True) & Q(pishnahad=True))[:6]
    return render(request,"homes/special_homes.html",{"homes":homes})


#---------------------------------------------------------------------

#کلاس برای نمایش تمام خانه ها بر اساس تارخ ثبت ان 
class All_Home(View):
    def get(self,request):
        homes=Homes.objects.filter(Q(is_active=True)).order_by("-register_date")[:30]
        return render(request,"homes/all_home.html",{"homes":homes})



#---------------------------------------------------------------------

#بهترین ملک
def best_home1(request):
    homes=Homes.objects.filter(Q(is_active=True)& Q(best_home=True)).order_by("-register_date")[:1]

    return render(request,"homes/best_home.html",{"homes":homes})


#----------------------------------------------------------------------








