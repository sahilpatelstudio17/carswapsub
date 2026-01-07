from django.contrib import admin
from .models import (
    ContactUs,
    SubscriptionPlan,
    Car,
    UserSubscription,
    SubscriptionBooking,
    SwapHistory
)

# ---------------------------
# Contact Us
# ---------------------------
@admin.register(ContactUs)
class ContactUsAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "phonenumber")
    search_fields = ("name", "email", "phonenumber")


# ---------------------------
# Subscription Plan
# ---------------------------
@admin.register(SubscriptionPlan)
class SubscriptionPlanAdmin(admin.ModelAdmin):
    list_display = ("plan_type", "price")
    list_editable = ("price",)
    search_fields = ("plan_type",)


# ---------------------------
# Car
# ---------------------------

from django.contrib import admin
from django.utils.html import format_html
from .models import Car


@admin.register(Car)
class CarAdmin(admin.ModelAdmin):
    list_display = ('brand', 'name', 'subscription_plan', 'is_available', 'image_tag')
    list_filter = ('subscription_plan', 'is_available')
    readonly_fields = ('image_tag',)

    def image_tag(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" width="100" style="border-radius:8px;" />',
                obj.image.url
            )
        return "-"

    image_tag.short_description = 'Car Image'


# ---------------------------
# User Subscription (Plan only)
# ---------------------------
@admin.register(UserSubscription)
class UserSubscriptionAdmin(admin.ModelAdmin):
    list_display = ("user", "plan", "is_active")
    list_filter = ("is_active", "plan")
    search_fields = ("user__username",)



"""
# ---------------------------
# Active Subscription with Car
# ---------------------------
@admin.register(Subscription)
class SubscriptionAdmin(admin.ModelAdmin):
    list_display = (
        "user",
        "car",
        "plan",
        "active",
        "start_date",
        "last_swap_date",
    )
    list_filter = ("active", "plan")
    search_fields = ("user__username", "car__name")
    date_hierarchy = "start_date"

"""
# ---------------------------
# Subscription Booking
# ---------------------------
@admin.register(SubscriptionBooking)
class SubscriptionBookingAdmin(admin.ModelAdmin):
    list_display = (
        "user",
        "car",
        "start_date",
        
        "is_active",
    )
    list_filter = ("is_active",)
    search_fields = ("user__username", "car__name")
    date_hierarchy = "start_date"


# ---------------------------
# Swap History
# ---------------------------
@admin.register(SwapHistory)
class SwapHistoryAdmin(admin.ModelAdmin):
    list_display = (
        "user",
        "old_car",
        "new_car",
        "swap_date",
    )
    search_fields = ("user__username", "old_car__name", "new_car__name")
    date_hierarchy = "swap_date"


