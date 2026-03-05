from django.urls import path
from .import views

urlpatterns = [
    path('getProductList',views.GetProductList.as_view(),name='getProductList'),
    path('getOrderList',views.GetOrderList.as_view(),name='getOrderList'),
    path('createProductList',views.CreateProductList.as_view(),name='createProductList'),
    path('createOrderList',views.CreateOrderList.as_view(),name='createOrderList'),
    path('getMobilePhoneList',views.GetMobilePhoneList.as_view(),name='getMobilePhoneList'),
    path('getLaptopList',views.GetLaptopList.as_view(),name='getLaptopList'),
    path('createMobilePhoneList',views.CreateMobilePhoneList.as_view(),name='createMobilePhoneList'),
    path('createLaptopList',views.CreateLaptopList.as_view(),name='createLaptopList'),
    path('getMobilePhone',views.GetMobilePhone.as_view(),name='getMobilePhone'),
]

