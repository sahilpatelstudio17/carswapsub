import datetime
import uuid
from django.db import models
from django.contrib.auth.models import User





"""class Subscription(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, default=1)
    car = models.ForeignKey(Car, on_delete=models.SET_NULL, blank=True)  # ← allow null
    plan = models.CharField(max_length=50)
    active = models.BooleanField(default=True)
    start_date = models.DateField(default=datetime.date.today)
    last_swap_date = models.DateField(null=True, blank=True)

    def __str__(self):
        car_name = self.car.name if self.car else "No Car"
        return f"{self.user.username} - {car_name} ({'Active' if self.active else 'Inactive'})"
"""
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
    price  = models.PositiveIntegerField()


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
            self.price = self.subscription_plan.price
        super().save(*args, **kwargs)

    
    def __str__(self):
        return f"{self.brand} {self.subscription_plan.price} {self.name} {self.subscription_plan}"
 
class UserSubscription(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    plan = models.ForeignKey(SubscriptionPlan, on_delete=models.CASCADE)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.user.username} - {self.plan.plan_type}"


class SubscriptionBooking(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    car = models.ForeignKey(Car, on_delete=models.CASCADE)
    subscription_plan = models.ForeignKey(SubscriptionPlan, on_delete=models.CASCADE)
    full_name = models.CharField(max_length=255)
    phone = models.CharField(max_length=15)
    email = models.EmailField()
    license_details = models.CharField(max_length=255)
    booking_date = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=50, default='Pending')
    is_active = models.BooleanField(default=True)

    def __str__(self):
          car_name = self.car.name if self.car else "No car"
          return f"{self.user.username} booked {car_name}"
    
    
    
    
    
    """user= models.ForeignKey(User,on_delete=models.CASCADE)
     car = models.ForeignKey(Car, on_delete=models.SET_NULL, null=True)
     start_date = models.DateField(default=datetime.date.today)
     is_active = models.BooleanField(default=True)

     
"""
"""class SwapHistory(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    new_car = models.ForeignKey(
        "Car",
        on_delete=models.SET_NULL,
        null=True,
        related_name="new_swaps"
    )
    swap_date = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.pk:  # only on creation
            subscription = SubscriptionBooking.objects.filter(
                user=self.user,
                is_active=True
            ).first()

            if not subscription:
                raise ValueError("No active subscription found for this user")

            # 🔥 FETCH OLD CAR FROM SUBSCRIPTION
            self.old_car = subscription.car

            # 🔥 UPDATE SUBSCRIPTION WITH NEW CAR
            subscription.car = self.new_car
            subscription.save()

        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.user.username}: {self.old_car} → {self.new_car}"
"""

from django.db import models
from django.contrib.auth.models import User

class SwapHistory(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    old_car = models.ForeignKey(
        Car,
        related_name="swap_old_car",
        on_delete=models.SET_NULL,
        null=True, blank=True
    )
    new_car = models.ForeignKey(
        Car,
        related_name="swap_new_car",
        on_delete=models.SET_NULL,
        null=True, blank=True
    )
    swap_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} swapped {self.old_car} → {self.new_car}"
