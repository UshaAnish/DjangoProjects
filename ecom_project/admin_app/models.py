from django.db import models

# Create your models here.
class UserTable(models.Model):
    username = models.CharField(max_length=50, unique=True)
    password = models.CharField(max_length=20)
    email=models.CharField(max_length=50,unique=True)
    phone = models.CharField(max_length=15, null=True, blank=True)     # ✅ New field
    address = models.TextField(null=True, blank=True)                  # ✅ New field

    def __str__(self):
        return self.username
   
        
class ProductTable(models.Model):
    name = models.CharField(max_length=50)
    description = models.TextField(max_length=200)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.IntegerField()
    image = models.ImageField(upload_to='products/', blank=True, null=True)
    
    def __str__(self):
        return self.name
    
class OrderTable(models.Model):
    STATUS_CHOICES = (
        ('PENDING', 'Pending'),
        ('SHIPPED', 'Shipped'),
        ('DELIVERED', 'Delivered'),
    )
    user = models.ForeignKey(UserTable, on_delete=models.CASCADE)
    order_date = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='PENDING')

    def __str__(self):
        return f"Order #{self.id} by {self.user.username}"

# class OrderTable(models.Model):
#     user = models.ForeignKey(UserTable, on_delete=models.CASCADE)
#     order_date = models.DateTimeField(auto_now_add=True)

#     def __str__(self):
#         return f"Order by {self.user.username} - {self.order_date}"

class OrderItem(models.Model):
    order = models.ForeignKey(OrderTable, on_delete=models.CASCADE)
    product = models.ForeignKey(ProductTable, on_delete=models.CASCADE)
    quantity = models.IntegerField()

    def __str__(self):
        return f"{self.quantity} - {self.product.name}"
