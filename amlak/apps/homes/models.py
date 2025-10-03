from django.db import models
from django.utils import timezone
from utils import FileUpload
from django.urls import reverse

#-------------------------------------------------------------------
class City(models.Model):
    city_name=models.CharField(verbose_name="شهر",max_length=20)
    is_active=models.BooleanField(verbose_name="وضعیت فعال/غیر فعال",default=True)
    slug=models.SlugField(max_length=200,null=True)
    file_upload=FileUpload("images","city")
    image_name=models.ImageField(upload_to=file_upload.upload_to,verbose_name="تصویر شهر",null=True,blank=True)
    register_date=models.DateField(default=timezone.now,null=True,blank=True)
    
    #تابع برای شمارش تعداد خانه هایموجود در هر شهر 
       
    def counter_number_of_home(self):
        count=0
        for item in self.homes_city.all():
            
            count+=1
        return count
    
    def get_absolute_url(self):
        return reverse("homes:display_city_listing", kwargs={"slug": self.slug})
    
    
    
    
    class Meta:
        verbose_name="شهر"
        verbose_name_plural='شهر ها '
        
    def __str__(self):
        return f"{self.city_name}"

#-------------------------------------------------------------------


class HomeGroup(models.Model):
    group_name=models.CharField(verbose_name="نام گروه",max_length=30,)
    slug=models.SlugField(max_length=200,null=True)
    register_date=models.DateTimeField(auto_now_add=True,verbose_name="تاریخ درج")
    published_date=models.DateTimeField(default=timezone.now,verbose_name="تاریخ انتشار")
    update_date=models.DateTimeField(auto_now=True,verbose_name="اخرین بروزرسانی")
    file_upload=FileUpload("images","homes_group")
    image_name=models.ImageField(upload_to=file_upload.upload_to,verbose_name="تصویر گروه خانه")
    description=models.TextField(blank=True,null=True,verbose_name="توضیحات گروه خانه")
    is_active=models.BooleanField(default=True,blank=True,verbose_name="وضعیت فعال/غیر فعال")
    group_parent=models.ForeignKey("HomeGroup",on_delete=models.CASCADE,null=True,blank=True,verbose_name="والد گروه",related_name="groups")
    is_active=models.BooleanField(default=True,blank=True,verbose_name="وضعیت فعال/غیر فعال")
 
    
    
    
    
    
    
    class Meta:
        verbose_name="گروه خانه "
        verbose_name_plural="گروهای خانه "
        
        
    def __str__(self):
        return f"{self.group_name}"




#-------------------------------------------------------------------

class Homes(models.Model):
    name=models.CharField(verbose_name="نام خانه ",null=True,blank=True,max_length=30)
    count_of_bedroom=models.IntegerField(verbose_name="تعداد اتاق خواب",default=1)
    count_of_bathroom=models.IntegerField(verbose_name="تعداد توالت و حمام",default=1)
    description=models.TextField(verbose_name="توضیحات ",null=True,blank=True)
    pishnahad=models.BooleanField(default=False,verbose_name="وضعیت برای قرار گیریی در لیست ویزگی های ویزه")
    best_home=models.BooleanField(verbose_name="وضعیت برای قرار گیریی در لیست بهرتین خانه",default=False)
    is_active=models.BooleanField(verbose_name="وضعیت فعال/غیر فعال",default=True)
    full_address=models.TextField(verbose_name="ادرس کامل")
    city=models.ForeignKey(City,on_delete=models.CASCADE,verbose_name="شهر خانه",related_name="homes_city")
    squre_meters=models.IntegerField(verbose_name="متراز خانه")
    floor_area=models.IntegerField(verbose_name="زیر بنا ")
    register_date=models.DateField(default=timezone.now)
    slug=models.SlugField(max_length=200,null=True)
    file_upload=FileUpload("image","product")
    image_name=models.ImageField(upload_to=file_upload.upload_to,verbose_name="تصویر خانه")
    home_group=models.ManyToManyField(HomeGroup,verbose_name="گروه خانه ",related_name="group_of_home")
    DEAL_CHOICES=[
        ("اجاره","اجاره"),
        ("رهن","رهن"),
        ("فروش","فروش"),
        ("سایر","سایر"),
    ]
    deale_type=models.CharField(choices=DEAL_CHOICES,verbose_name="وضعیت فروش",max_length=20,null=True,blank=True)
    price=models.DecimalField(max_digits=20,decimal_places=3,verbose_name="قیمت",null=True,blank=True
                              )
    
    
    def __str__(self):
        return f"{self.name}"
    
    
    class Meta:
        verbose_name='خانه '
        verbose_name_plural="خانه ها "

#-------------------------------------------------------------------

class Feature(models.Model):
    feature_name=models.CharField(max_length=100,verbose_name="نام ویزگی")
    home_group=models.ManyToManyField(HomeGroup,verbose_name="گروه خانه",related_name='features_of_groups')
    def __str__(self):
        return self.feature_name
    
    
    class Meta:
        verbose_name="ویزگی"
        verbose_name_plural="ویزگی ها"


      
        
#-------------------------------------------------------------------
        
        
class FeatureValue(models.Model):
    value_title=models.CharField(max_length=100,verbose_name="مقدار ویزگی")
    feature=models.ForeignKey(Feature,on_delete=models.CASCADE,verbose_name="ویزگی",related_name="feature_values")
    
    def __str__(self):
        return f"{self.id}  {self.value_title}"
    
    class Meta:
        verbose_name="مقدار ویزگی"
        verbose_name_plural="مقدار ویزگی ها"
        

#-------------------------------------------------------------------

class HomeFeature(models.Model):
    home=models.ForeignKey(Homes,on_delete=models.CASCADE,verbose_name="خانه",related_name="homes_feature")
    feature=models.ForeignKey(Feature,on_delete=models.CASCADE,verbose_name="ویزگی")
    value=models.CharField(max_length=100,verbose_name="مقدارویزگی خانه")
    filter_value=models.ForeignKey(FeatureValue,null=True,blank=True,on_delete=models.CASCADE,verbose_name="مقدار فیلتر")

    
    
    class Meta:
        verbose_name="ویزگی خانه"
        verbose_name_plural="ویزگی های خانه ها "
        
        
 
 
#------------------------------------------------------------------- 
 
        
class HomeGallery(models.Model):
    homes=models.ForeignKey(Homes,on_delete=models.CASCADE,verbose_name="خانه",related_name="gallery_images")
    file_upload=FileUpload("images","home_gallery")
    image_name=models.ImageField(upload_to=file_upload.upload_to,verbose_name="نصویر خانه")
    
    
    class Meta:
        verbose_name="تصویر"
        verbose_name_plural="تصاویر"    



#-------------------------------------------------------------------

class About(models.Model):
    name=models.CharField(verbose_name="نام  ",null=True,blank=True,max_length=30)
    family=models.CharField(verbose_name="فامیلی",null=True,blank=True,max_length=30)
    email=models.CharField(verbose_name="ایمیل",null=True,blank=True,max_length=30)
    mobile_number=models.CharField(verbose_name="تلفن",max_length=30)
    home=models.ForeignKey(Homes,on_delete=models.CASCADE,verbose_name="خانه انتخاب شده",related_name="selected_home")
    message=models.TextField(verbose_name="پیام")
    is_call=models.BooleanField(verbose_name="وضعیت تماس ",default=False)
    
    
    class Meta:
        verbose_name="پیام کاربران"
        verbose_name_plural="پیام های کاربران"
        
    def __str__(self):
        return f"{self.name} = {self.message}"









