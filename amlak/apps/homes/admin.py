from django.contrib import admin
from .models import City,HomeGroup,Homes,Feature,FeatureValue,HomeFeature,HomeGallery,About
#----------------------------------------------------------------

@admin.register(City)
class CityAdmin(admin.ModelAdmin):
    list_display=("city_name","is_active")
    list_filter=("city_name",)
    
#----------------------------------------------------------------


@admin.register(HomeGroup)
class HomeGroupAdmin(admin.ModelAdmin):
    list_display=("group_name","is_active","group_parent")
    list_filter=('is_active',)
    ordering=("is_active","register_date")
    list_editable=("is_active",)
    
    
#----------------------------------------------------------------    



class HomeFeatureAdmin(admin.TabularInline):
    model=HomeFeature
    extra=4
    
class HomeGalleyAdmin(admin.TabularInline):
    model=HomeGallery
    extra=3

def active_homes(modeladmin,request,queryset):
    res=queryset.update(is_active=True)
    message=f"تعداد {res}خانه فعال شد "
    modeladmin.message_user(request,message)
    
def de_active_homes(modeladmin,request,queryset):
    res=queryset.update(is_active=False)
    message=f"تعداد{res}خانه غیر فعال شد "
    modeladmin.message_user(request,message)
    

    
@admin.register(Homes)

class HomesAdmin(admin.ModelAdmin):
    list_display=("name","is_active","count_of_bedroom","count_of_bathroom","city","deale_type","price","squre_meters","floor_area")
    list_filter=("is_active",)
    ordering=("register_date",)
    list_editable=("is_active",)
    inlines=[HomeFeatureAdmin,HomeGalleyAdmin]
    actions=[active_homes,de_active_homes]
    
    
#----------------------------------------------------------------
    
    
    
class FeatureValueAdmin(admin.TabularInline):
    model=FeatureValue
    extra=3


@admin.register(Feature)
class FeatureAdmin(admin.ModelAdmin):
    list_display=("feature_name",)
    inlines=[FeatureValueAdmin,]
    
    
#----------------------------------------------------------------

@admin.register(About)

class AboutAdmin(admin.ModelAdmin):
    list_display=("name","family","mobile_number","is_call")
    list_filter=("is_call",)
    list_editable=("is_call",)







