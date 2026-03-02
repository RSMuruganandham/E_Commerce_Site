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
        mobile_phones = MobilePhone.objects.all()
        serializer = GetMobilePhoneSerializer(mobile_phones,many=True)
        return Response (serializer.data)
class CreateLaptopList(APIView):
    permission_classes = []
    authentication_classes = []
    def post (self,request):
        laptops = Laptop.objects.all()
        serializer = GetLaptopSerializer(laptops,many=True)
        return Response (serializer.data)
    
# ======= Update views here =====

class UpdateProductList(APIView):
    permission_classes = [IsAuthenticated]
    authentication_classes = [TokenAuthentication,SessionAuthentication]
    def post(self,request):
        data = request.data
        products = Product.objects.get(id=data['id'])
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
    
# ======= Delete viws here =========

class DeleteProductList(APIView):
    def post(self,request):
        data = request.data 
        products =Product.objects.get(id=data.get('id'))
        products.delete()
        return Response({'message':'Product deleted successfully'})
    
class DeleteOrderList(APIView):
    def post(self,request):
        data = request.data
        order = Order.objects.get(id=data.get('id'))
        order.delete()
        return Response({'message':'Order deleted successfully'})