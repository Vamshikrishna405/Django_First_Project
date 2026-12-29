from django.db import models

# Create your models here.
class Customer(models.Model):
    name = models.CharField(max_length=20)
    email = models.EmailField(unique=True)

    def __str__(self):
        return f'{self.name}'

class Product(models.Model):
    title = models.CharField(max_length=20)
    description = models.TextField(max_length=300)
    price = models.DecimalField(max_digits=10,decimal_places=2)
    stock = models.PositiveIntegerField()
    thumnail = models.URLField(max_length=500)

    def __str__(self):
        return f'{self.title},{self.price},{self.stock}' 

class Order(models.Model):
    customer = models.ForeignKey(Customer,on_delete=models.PROTECT)
    product = models.ForeignKey(Product,on_delete=models.PROTECT)
    quantity = models.PositiveIntegerField()
    ordered_at = models.DateTimeField(auto_now_add=True)
