from django.shortcuts import render

# Create your views here.
from .models import MobilePhone,Laptop
from rest_framework.views import APIView
from rest_framework.response import Response 
from .responses_serializer import GetMobilePhoneSerializer,GetLaptopSerializer
from rest_framework.permissions import IsAuthenticated
from rest_framework.authentication import TokenAuthentication,SessionAuthentication


class GetProductList(APIView):
    permission_classes = []
    authentication_classes = []
    def get (self,request):
        products = Product.objects.all()
        serializer = GetProductSerializer(products,many=True)
        return Response (serializer.data)
class GetOrderList(APIView):
    permission_classes = [IsAuthenticated]
    authentication_classes = [TokenAuthentication,SessionAuthentication]
    def get (self,request):
        orders = Order.objects.all()
        serializer = GetOrderSerializer(orders,many=True)
        return Response (serializer.data)
    
class GetMobilePhoneList(APIView):
    authentication_classes = []
    permission_classes = []
    def get(self,request):
        mobile_phones = MobilePhone.objects.all()
        serializer = GetMobilePhoneSerializer(mobile_phones, many=True)
        print(serializer.data)
        return Response (serializer.data)
        # return Response ({"A" : "B"})0

class GetLaptopList(APIView):
    permission_classes = []
    authentication_classes = []
    def get (self,request):
        laptops = Laptop.objects.all()
        serializer = GetLaptopSerializer(laptops,many=True)
        return Response (serializer.data)


    
# ======== Create your views here. ========

class CreateProductList(APIView):
    permission_classes = [IsAuthenticated]
    authentication_classes = [TokenAuthentication,SessionAuthentication]
    def post (self,request):
        products = Product.objects.all()
        serializer = GetProductSerializer(products,many=True)
        return Response (serializer.data)
    
class CreateOrderList(APIView):
    permission_classes = [IsAuthenticated]
    authentication_classes = [TokenAuthentication,SessionAuthentication]
    def post (self,request):
        orders = Order.objects.all()
        serializer = GetOrderSerializer(orders,many=True)
        return Response (serializer.data)
    
class CreateMobilePhoneList(APIView):
    permission_classes = []
    authentication_classes = []
    def post (self,request):
        data = request.data 
        mobile_phones = {}
        mobile_phones['name'] = data['name']
        mobile_phones['price'] = data['price']
        mobile_phones['image_url'] = data['image_url']
        mobile_phones['rating'] = data['rating']
        mobile_phones['description'] = data['description']
        mobile_phone = MobilePhone.objects.create(**mobile_phones)
        serializer = GetMobilePhoneSerializer(mobile_phone)
        return Response(serializer.data)
class CreateLaptopList(APIView):
    permission_classes = []
    authentication_classes = []
    def post (self,request):
        data = request.data 
        laptops = {}
        laptops['name'] = data['name']
        laptops['price'] = data['price']
        # laptops['image_url'] = data['image_url']
        laptops['rating'] = data['rating']
        laptops['description'] = data['description']
        laptop = Laptop.objects.create(**laptops)
        serializer = GetLaptopSerializer(laptop)
        return Response (serializer.data)
    
# ======= Update views here =====

class UpdateProductList(APIView):
    permission_classes = [IsAuthenticated]
    authentication_classes = [TokenAuthentication,SessionAuthentication]
    def post(self,request):
        data = request.data
        products = Product.objects.get(id=data['id'])
        products.name = data['name']
        products.price = data['price']
        products.description = data['description']
        products.save()
        return Response({'message':'Product updated successfully'})

class UpdateOrderList(APIView):
    permission_classes = [IsAuthenticated]
    authentication_classes = [TokenAuthentication,SessionAuthentication]
    def post(self,request):
        data = request.data
        order = Order.objects.get(id=data.get('id'))
        order.save()
        return Response({'message':'Order updated successfully'})
    
class UpdateMobilePhoneList(APIView):
    permission_classes = []
    authentication_classes = []
    def post(self,request):
        data = request.data 
        mobile_phones = MobilePhone.objects.get(id=data['id'])
        mobile_phones.name = data['name']
        mobile_phones.price = data['price']
        mobile_phones.image_url = data['image_url']
        mobile_phones.rating = data['rating']
        mobile_phones.description = data['description']
        mobile_phones.save()
        return Response("Mobile phone updated successfully")

class UpdateLaptopList(APIView):
    permission_classes = []
    authentication_classes = []
    def post(self,request):
        data = request.data 
        laptops = Laptop.objects.get(id=data['id'])
        laptops.name = data['name']
        laptops.price = data['price']
        laptops.image_url = data['image_url']
        laptops.rating = data['rating']
        laptops.description = data['description']
        laptops.save()
        return Response("Laptop updated successfully")
    
# ======= Delete viws here =========

class DeleteProductList(APIView):
    def post(self,request):
        data = request.data 
        products =Product.objects.get(id=data['id'])
        products.delete()
        return Response({'message':'Product deleted successfully'})
    
class DeleteOrderList(APIView):
    def post(self,request):
        data = request.data
        order = Order.objects.get(id=data['id'])
        order.delete()
        return Response({'message':'Order deleted successfully'})
    
class DeleteMobilePhoneList(APIView):
    def post(self,request):
        data = request.data 
        mobile_phones = MobilePhone.objects.get(id=data['id'])
        mobile_phones.delete()
        return Response ("Mobile Phones deleted successfully")
    
class DeleteLaptopList(APIView):
    def post(self,request):
        data = request.data 
        laptops = Laptop.objects.get(id=data['id'])
        laptops.delete()
        return Response("laptop delete successfully")
    
class GetMobilePhone(APIView):
    def get(self,request):
        print("Apple")
        data = request.data
        print(data)
        return Response({"a" : "Mobile Phone retrieved successfully"})
        # name = data['name']
        # mobile_phones = MobilePhone.objects.filter(name=name)
    