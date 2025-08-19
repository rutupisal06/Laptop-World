"""
URL configuration for laptopshop project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path 
from myapp import views
from django.conf.urls.static import static
from django.conf import settings

urlpatterns = [
    path('admin/', admin.site.urls), 
    path('', views.home),
    path('about/', views.about),
    path('contact/', views.contact),
    path('register/', views.register),
    path('login/', views.ulogin),
    path('cart/',views.cart),
    path('logout/', views.ulogout),
    path('product_details/<pid>/',views.product_details),
    path('filterbycategory/<cid>/',views.filterbycategory),
    path('sortbyprice/<sid>/',views.sortbyprice),
    path('pricefilter/',views.pricefilter),
    path('addtocart/<pid>/',views.addtocart),
    path('removecart/<cid>/',views.removecart),
    path('updateqty/<x>/<cid>/',views.updateqty),
    path('checkaddress',views.checkaddress),
    path('placeorder/',views.placeorder),
    path('fetchorder/',views.fetchorder),
    path('makepayment/',views.makepayment),
    # path('email_send/', views.email_send, name='email_send'),
    # path('',include ('myapp.urls')),  

    path('update_order_status/',views.update_order_status),
    #path('order_history/',views.order_history),

    

]


urlpatterns+=static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT) 
    

