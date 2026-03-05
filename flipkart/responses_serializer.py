from rest_framework import serializers
from .models import MobilePhone,Laptop

# class GetProductSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = Product
#         fields = ['id','name','description','price','stock','rating']
        
class GetMobilePhoneSerializer(serializers.ModelSerializer):
    
    is_available = serializers.SerializerMethodField()
    name = serializers.SerializerMethodField()
    class Meta:
        model = MobilePhone
        fields = ['id','name','price','image_url','rating','description','is_available']
        
    def get_is_available(self, obj):
        return True

    def get_name(self, obj):
        return obj.name + " CP-9"
class GetLaptopSerializer(serializers.ModelSerializer):
    class Meta:
        model = Laptop
        fields = ['id','name','price','image_url','rating','description']

# class GetOrderSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = Order
#         fields = ['id','product','quantity','total_price','order_date']
        