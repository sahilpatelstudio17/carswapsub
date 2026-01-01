import datetime
import uuid
from django.db import models
from django.contrib.auth.models import User





class ContactUs(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phonenumber = models.CharField(max_length=15)
    message = models.TextField()

    def __str__(self):
        return self.name

import uuid
class SubscriptionPlan(models.Model):
    BASIC = 'basic'
    PREMIUM = 'premium'
    LUXURY = 'luxury'

    PLAN_CHOICES = [
        (BASIC, 'Basic'),
        (PREMIUM, 'Premium'),
        (LUXURY, 'Luxury'),
    ]

    plan_type = models.CharField(
        max_length=10,
        choices=PLAN_CHOICES,
        unique=True
    )
    price = models.PositiveIntegerField()


    def __str__(self):
        return f"{self.plan_type.title()} - ₹{self.price}"

class Car(models.Model):
    BASIC = 'basic'
    PREMIUM = 'premium'
    LUXURY = 'luxury'

    PLAN_CHOICES = [
            (BASIC, 'Basic'),
            (PREMIUM, 'Premium'),
            (LUXURY, 'Luxury'),
    ]
    
    brand = models.CharField(max_length=100)
    name = models.CharField(max_length=100)
    car_uid = models.UUIDField(default=uuid.uuid4, unique=True, editable=False)
    image = models.ImageField(upload_to='cars/')
    subscription_plan = models.ForeignKey(SubscriptionPlan, on_delete=models.CASCADE ,default=1  )
    is_available = models.BooleanField(default=True)

    def save(self, *args, **kwargs):
        if self.subscription_plan:
            self.daily_price = self.subscription_plan.price
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.brand} {self.name} {self.daily_price} {self.subscription_plan}"
 
class UserSubscription(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    plan = models.ForeignKey(SubscriptionPlan, on_delete=models.CASCADE)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.user.username} - {self.plan.plan_type}"

from django.db import models

class SubscriptionBooking(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phonenumber = models.CharField(max_length=15)
    subscription_type = models.CharField(
        max_length=20,
        choices=[
            ('basic', 'Basic'),
            ('premium', 'Premium'),
            ('luxury', 'Luxury'),
        ]
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class Subscription(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, default=1)
    car = models.ForeignKey(Car, on_delete=models.SET_NULL, null=True, blank=True)  # ← allow null
    plan = models.CharField(max_length=50)
    active = models.BooleanField(default=True)
    start_date = models.DateField(default=datetime.date.today)
    last_swap_date = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"{self.user.username} - {self.car.name} ({'Active' if self.active else 'Inactive'})"

    
from django.db import models
from django.contrib.auth.models import User

class SwapHistory(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    old_car = models.ForeignKey(Car, on_delete=models.SET_NULL, null=True, related_name='old_car')
    new_car = models.ForeignKey(Car, on_delete=models.SET_NULL, null=True, related_name='new_car')
    date = models.DateTimeField(auto_now_add=True)
    plan = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.user.username} swapped {self.previous_car} for {self.new_car} on {self.swap_date}"

class BOOKING(models.Model):
     user= models.ForeignKey(User,on_delete=models.CASCADE)
     car = models.ForeignKey(Car, on_delete=models.SET_NULL, null=True)
     start_date = models.DateField(default=datetime.date.today)
     end_date = models.DateField(null=True,blank=True)
     is_active = models.BooleanField(default=True)

     def __str__(self):
          return f"{self.user.username} booked {self.car.name}"