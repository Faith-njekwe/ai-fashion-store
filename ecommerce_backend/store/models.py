from django.db import models
from django.contrib.auth.models import User


from django.db import models

class BaseProduct(models.Model):
    SIZE_CHOICES = [
        ('XS', 'Extra Small'),
        ('S', 'Small'),
        ('M', 'Medium'),
        ('L', 'Large'),
        ('XL', 'Extra Large'),
        ('XXL', 'Double Extra Large'),
    ]

    name = models.CharField(max_length=255)
    description = models.TextField()
    price = models.DecimalField(max_digits=8, decimal_places=2)
    size = models.CharField(max_length=3, choices=SIZE_CHOICES, null=True, blank=True)
    color = models.CharField(max_length=50)
    image = models.ImageField(upload_to='products/', null=True, blank=True)

    class Meta:
        abstract = True  # This ensures this model won't create its own table

    def __str__(self):
        return f"{self.name} - {self.color} ({self.size})"


class MenProduct(BaseProduct):
    class Meta:
        app_label = 'store'
        verbose_name = "Men's Product"
        verbose_name_plural = "Men's Products"


class WomenProduct(BaseProduct):
    class Meta:
        app_label = 'store'
        verbose_name = "Women's Product"
        verbose_name_plural = "Women's Products"


class ChildrenProduct(BaseProduct):
    class Meta:
        app_label = 'store'
        verbose_name = "Children's Product"
        verbose_name_plural = "Children's Products"

class Accessory(models.Model):
    ACCESSORY_TYPES = [
        ('jewelry', 'Jewelry'),
        ('bags', 'Bags'),
        ('hats', 'Hats'),
        ('scarves', 'Scarves'),
        ('belts', 'Belts'),
        ('sunglasses', 'Sunglasses'),
        ('watches', 'Watches'),
    ]
    
    name = models.CharField(max_length=255)
    description = models.TextField()
    price = models.DecimalField(max_digits=8, decimal_places=2)
    accessory_type = models.CharField(max_length=20, choices=ACCESSORY_TYPES)
    color = models.CharField(max_length=50)
    material = models.CharField(max_length=100, null=True, blank=True)
    image = models.ImageField(upload_to='accessories/', null=True, blank=True)

    
    class Meta:
        verbose_name_plural = "Accessories"
    
    def __str__(self):
        return f"{self.name} - {self.color}"



"""""
class Wishlist(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    added_at = models.DateTimeField(auto_now_add=True)
"""