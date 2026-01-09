from rest_framework import serializers
from .models import Car, SubscriptionBooking, UserSubscription

class CarSerializer(serializers.ModelSerializer):
    class Meta:
        model = Car
        fields = '__all__'


class SubscriptionBookingSerializer(serializers.ModelSerializer):
    class Meta:
        model = SubscriptionBooking
        fields = '__all__'


class UserSubscriptionSerializer(serializers.ModelSerializer):
    plan_type = serializers.CharField(source='plan.plan_type')

    class Meta:
        model = UserSubscription
        fields = ['plan_type', 'is_active']
