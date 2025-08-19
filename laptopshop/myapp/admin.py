from django.contrib import admin
from .models import Product, Order
# Register your models here.

class productAdmin(admin.ModelAdmin):
    list_display=['id','pname','price','offer_price','category']
admin.site.register(Product, productAdmin)


admin.site.register(Order)