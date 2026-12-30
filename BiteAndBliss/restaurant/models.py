
from django.db import models


class Dish(models.Model):

    CATEGORY_CHOICES = [
        ('pizza', 'Pizza'),
        ('burger', 'Burger'),
        ('pasta', 'Pasta'),
        ('dessert', 'Dessert'),
        ('drinks', 'Drinks'),
        ('other', 'Other'),
    ]

    name = models.CharField(max_length=150)
    description = models.TextField()
    price = models.DecimalField(max_digits=8, decimal_places=2)
    category = models.CharField(
        max_length=20,
        choices=CATEGORY_CHOICES
    )
    image = models.ImageField(upload_to='dishes/')
    available = models.BooleanField(default=True)

    def __str__(self):
        return self.name



class Order(models.Model):

    customer_name = models.CharField(max_length=150)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    address = models.TextField()

    total_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Order #{self.id} - {self.customer_name}"


class OrderItem(models.Model):

    order = models.ForeignKey(
        Order,
        on_delete=models.CASCADE,
        related_name='items'
    )

    dish = models.ForeignKey(
        Dish,
        on_delete=models.PROTECT
    )

    quantity = models.PositiveIntegerField(default=1)

    price = models.DecimalField(
        max_digits=8,
        decimal_places=2
    )

    def __str__(self):
        return f"{self.dish.name} x {self.quantity}"
