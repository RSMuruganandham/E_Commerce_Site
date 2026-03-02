from django.contrib import admin

# Register your models here.
from .models import MobilePhone,Laptop

# admin.site.register(Product)
# admin.site.register(Order)
admin.site.register(MobilePhone)
admin.site.register(Laptop)