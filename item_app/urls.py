from django.urls import path 
from . import views

urlpatterns =[
    path('site_login/',views.site_login,name="site_login"),
    path('addcategory/',views.addcategory,name="addcategory"),
    path('addcat_submit/',views.addcat_submit,name="addcat_submit"),
    path('addcompany/',views.addcompany,name="addcompany"),
    path('addcompany_submit/',views.addcompany_submit,name="addcompany_submit"),
    path('addcustomer/',views.addcustomer,name="addcustomer"),
    path('addcustomer_submit/',views.addcustomer_submit,name="addcustomer_submit"),
    path('additem/',views.additem,name="additem"),
    path('additem_submit/',views.additem_submit,name="additem_submit"),
    path('site_login_submit/',views.site_login_submit,name="site_login_submit"),
    path('logout/',views.logout,name="logout"),
    path('addcountry/',views.addcountry,name="addcountry"),
    path('addcountry_submit/',views.addcountry_submit,name="addcountry_submit"),
    path('addstate/',views.addstate,name="addstate"),
    path('addstate_submit/',views.addstate_submit,name="addstate_submit"),
    path('addcity/',views.addcity,name="addcity"),
    path('addcity_submit/',views.addcity_submit,name="addcity_submit"),




    ]