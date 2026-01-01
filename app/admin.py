from django.contrib import admin
from .models import Car , ContactUs , SubscriptionPlan , SwapHistory , UserSubscription 
from django.utils.html import format_html


# Configure the ContactUs admin display
class ContactUsAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'phonenumber', 'message')
    # Optional: Add filters and search capabilities
    list_filter = ('name',)
    search_fields = ('name', 'email', 'phonenumber')

# Configure the Booking admin display
"""class BookingAdmin(admin.ModelAdmin):
    list_display = (
        'name', 
        'email', 
        'phonenumber', 
        'pickuplocation', 
        'dropofflocation', 
        'pickupdate', 
        'returndate'
    )
    # Optional: Add filters and search capabilities
    list_filter = ('pickupdate', 'returndate')
    search_fields = ('name', 'email', 'phonenumber', 'pickuplocation')
"""
from django.contrib import admin
from .models import Car, SubscriptionPlan

class CarAdmin(admin.ModelAdmin):
    list_display = ('brand', 'name', 'subscription_plan', 'is_available')
    list_filter = ('subscription_plan', 'is_available')
    readonly_fields = ('image_tag',)


    def image_tag(self, obj):
        if obj.image:
            return format_html('<img src="{}" width="100" />', obj.image.url)
        return "-"
    image_tag.short_description = 'Image'




class SubscriptionPlanAdmin(admin.ModelAdmin):
    list_display = ('plan_type', 'price')



from django.contrib import admin
from .models import SubscriptionBooking

class SubscriptionBookingAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'phonenumber', 'subscription_type', 'created_at')
    search_fields = ('name', 'email', 'phonenumber')
    list_filter = ('subscription_type',)

from django.contrib import admin
from .models import SwapHistory

class SwapHistoryAdmin(admin.ModelAdmin):
    list_display = ('user', 'previous_car', 'new_car', 'swap_date')
    list_filter = ('swap_date',)
    search_fields = ('user__username', 'previous_car__name', 'new_car__name')



# Register your models with their custom admin classes
admin.site.register(SubscriptionBooking, SubscriptionBookingAdmin)
admin.site.register(ContactUs, ContactUsAdmin)
#admin.site.register(Booking, BookingAdmin)
admin.site.register(Car, CarAdmin)  # Registering the Car model as well
admin.site.register(SwapHistory, SwapHistoryAdmin)
admin.site.register(SubscriptionPlan,SubscriptionPlanAdmin)
admin.site.register(UserSubscription)

