from django.urls import path
import apps.homes.views as vv

app_name="homes"
urlpatterns = [
    path("show_city/",vv.show_city,name="show_city"),
    path("display_city_listing/<slug:slug>",vv.Display_City_Listing.as_view(),name="display_city_listing"),
    path("listing_detail/<slug:slug>",vv.Listing_Detail.as_view(),name="listing_detail"),
    path("special_home/",vv.special_home,name="special_home"),
    path("all_home/",vv.All_Home.as_view(),name="all_home"),
    path("best_home/",vv.best_home1,name="best_home"),
]
