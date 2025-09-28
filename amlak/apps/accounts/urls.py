from django.urls import path
import apps.accounts.views as vv

app_name="accounts"
urlpatterns = [
    path("checkuser/",vv.CheckUser.as_view(),name="checkuser"),
    path("register/",vv.RegisterUser.as_view(),name="register"),
    path("login/",vv.LoginUser.as_view(),name="login"),
    path("logout_user/",vv.logout_user,name="logout_user"),

]
