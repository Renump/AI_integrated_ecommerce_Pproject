from django.db import models
from django.contrib.auth.models import AbstractUser

# ✅ Custom user model
class User_Admin(AbstractUser):
    def __str__(self):
        return self.username


# ✅ Category Model
class Category(models.Model):
    name = models.CharField(max_length=20)

    def __str__(self):
        return self.name


# ✅ Product Model
class Product(models.Model):
    name = models.CharField(max_length=50)
    price = models.IntegerField(default=0)
    
     # ✅ Add this new field for product stock/quantity
    stock = models.PositiveIntegerField(default=1)
  
    description = models.CharField(max_length=200, default='', blank=True, null=True)
    image = models.ImageField(upload_to='products/')

    @staticmethod
    def get_all_products():
        return Product.objects.all()

    def __str__(self):
        return self.name


# ✅ Cart Model (NEW)
class Cart(models.Model):
    user = models.ForeignKey(User_Admin, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    added_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'product')  # Prevents duplicate product entries per user

    def __str__(self):
        return f"{self.user.username} - {self.product.name} (x{self.quantity})"

    @property
    def total_price(self):
        return self.product.price * self.quantity
    
    
    # ✅ Admin Dashboard Model (ADD THIS PART AT THE END)
class AdminDashboard(models.Model):
    admin_user = models.ForeignKey(User_Admin, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE, null=True, blank=True)
    action = models.CharField(max_length=50)  # e.g., "Added Product", "Updated Product", "Deleted Product"
    timestamp = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.admin_user.username} - {self.action} ({self.timestamp.strftime('%Y-%m-%d %H:%M')})"
