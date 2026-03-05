from django.db import models

# Create your models here.

# class Product(models.Model):
#     name = models.CharField(max_length=100)
#     description = models.TextField()
#     price = models.DecimalField(max_digits=10, decimal_places=2)
#     stock = models.IntegerField(default=0)
#     rating = models.DecimalField(max_digits=3, decimal_places=2, default=0.00)
#     photo = models.ImageField(upload_to='product_photos/', null=True, blank=True)
    
    
# class Order(models.Model):
#     product = models.ForeignKey(Product, on_delete=models.CASCADE)
#     quantity = models.IntegerField(default=1)
#     total_price = models.DecimalField(max_digits=10, decimal_places=2)
#     order_date = models.DateTimeField(auto_now_add=True)
    

class MobilePhone(models.Model):
    product_id = models.CharField(max_length=10, unique=True) 
    name = models.CharField(max_length=255)
    price = models.IntegerField()
    image_url = models.URLField(max_length=500, blank=True)
    rating = models.FloatField()
    description = models.TextField()

    def __str__(self):
        return self.name
    
class Laptop(models.Model):
    product_id = models.CharField(max_length=10, unique=True) 
    name = models.CharField(max_length=255)
    price = models.IntegerField()
    image_url = models.URLField(max_length=500, blank=True)
    rating = models.FloatField()
    description = models.TextField()

    def __str__(self):
        return self.name 