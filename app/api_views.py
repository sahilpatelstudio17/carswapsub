from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import status
from django.shortcuts import get_object_or_404
from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken

from .models import Car, SubscriptionPlan, UserSubscription, SubscriptionBooking, SwapHistory


# ======================
#  Signup API
# ======================


from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth.models import User

class APISignupView(APIView):
    def post(self, request):
        data = request.data
        username = data.get('username')
        password = data.get('password')
        confirm_password = data.get('confirm_password')
        email = data.get('email')
        first_name = data.get('first_name')
        last_name = data.get('last_name')

        if password != confirm_password:
            return Response({"detail": "Passwords do not match"}, status=status.HTTP_400_BAD_REQUEST)

        if User.objects.filter(username=username).exists():
            return Response({"detail": "Username already exists"}, status=status.HTTP_400_BAD_REQUEST)

        if User.objects.filter(email=email).exists():
            return Response({"detail": "Email already registered"}, status=status.HTTP_400_BAD_REQUEST)

        user = User.objects.create_user(
            username=username,
            password=password,
            email=email,
            first_name=first_name,
            last_name=last_name
        )

        # create and return an access token so the frontend can auto-login
        try:
            refresh = RefreshToken.for_user(user)
            access_token = str(refresh.access_token)
        except Exception:
            access_token = None

        return Response({
            "detail": "Account created successfully",
            "user_id": user.id,
            "username": user.username,
            "token": access_token,
            "next": "/plans/"
        }, status=status.HTTP_201_CREATED)



# ======================
# LOGIN API
# ======================
class LoginAPI(APIView):
    permission_classes = []

    def post(self, request):
        user = authenticate(
            username=request.data.get("username"),
            password=request.data.get("password")
        )
        if not user:
            return Response({"detail": "Invalid credentials"}, status=status.HTTP_401_UNAUTHORIZED)

        refresh = RefreshToken.for_user(user)
        return Response({
            "token": str(refresh.access_token),
            "user_id": user.id
        })





# ======================
# SUBSCRIPTION PLANS API
# ======================
# views.py
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import SubscriptionPlan, UserSubscription

class APISelectSubscription(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        # Check if user already has a subscription
        try:
            user_sub = UserSubscription.objects.get(user=request.user)
            return Response({
                "subscribed": True,
                "plan": {
                    "name": user_sub.plan.plan_type.title(),
                    "price": user_sub.plan.price
                }
            })
        except UserSubscription.DoesNotExist:
            # Return all available subscription plans
            plans = SubscriptionPlan.objects.all()
            plan_list = []
            for plan in plans:
                plan_list.append({
                    "id": plan.id,
                    "name": plan.plan_type.title(),
                    "price": plan.price,
                    "features": "Some features here"  # replace with actual if you have
                })
            return Response({
                "subscribed": False,
                "plans": plan_list
            })


# ======================
# CAR LIST API
# ======================
class CarListAPI(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        """Return cars available for user's subscription"""
        try:
            subscription = UserSubscription.objects.get(user=request.user, is_active=True)
        except UserSubscription.DoesNotExist:
            return Response({"detail": "No active subscription"}, status=status.HTTP_403_FORBIDDEN)

        cars = Car.objects.filter(subscription_plan=subscription.plan, is_available=True)

        return Response([
            {
                "id": car.id,
                "name": car.name,
                "brand": car.brand,
                "plan": car.subscription_plan.plan_type,
                "price": car.subscription_plan.price
            } for car in cars
        ], status=status.HTTP_200_OK)


# ======================
# CHECKOUT / BOOK CAR API
# ======================
class CheckoutCarAPI(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, car_id):
        """Book a car"""
        # Check for existing pending booking
        if SubscriptionBooking.objects.filter(user=request.user, status="Pending").exists():
            return Response({"detail": "Active booking already exists"}, status=status.HTTP_400_BAD_REQUEST)

        car = get_object_or_404(Car, id=car_id, is_available=True)

        # Get user's subscription
        try:
            subscription = UserSubscription.objects.get(user=request.user, is_active=True)
        except UserSubscription.DoesNotExist:
            return Response({"detail": "No active subscription"}, status=status.HTTP_403_FORBIDDEN)

        if car.subscription_plan != subscription.plan:
            return Response({"detail": "Subscription plan mismatch"}, status=status.HTTP_403_FORBIDDEN)

        # Create booking
        SubscriptionBooking.objects.create(
            user=request.user,
            car=car,
            subscription_plan=car.subscription_plan,
            full_name=request.data.get("full_name", ""),
            phone=request.data.get("phone", ""),
            email=request.data.get("email", ""),
            license_details=request.data.get("license_details", "")
        )

        car.is_available = False
        car.save()

        return Response({"detail": "Car booked successfully"}, status=status.HTTP_201_CREATED)


# ======================
# SWAP CAR API
# ======================
class SwapCarAPI(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        new_car_id = request.data.get("new_car_id")

        booking = SubscriptionBooking.objects.filter(user=request.user, status="Pending").first()
        if not booking:
            return Response({"detail": "No active booking"}, status=status.HTTP_404_NOT_FOUND)

        new_car = get_object_or_404(Car, id=new_car_id, is_available=True)

        if new_car.subscription_plan != booking.subscription_plan:
            return Response({"detail": "Cannot swap outside your plan"}, status=status.HTTP_403_FORBIDDEN)

        old_car = booking.car
        old_car.is_available = True
        old_car.save()

        new_car.is_available = False
        new_car.save()

        booking.car = new_car
        booking.save()

        SwapHistory.objects.create(user=request.user, old_car=old_car, new_car=new_car)

        return Response({"detail": "Car swapped successfully"}, status=status.HTTP_200_OK)


# ======================
# Logout API
# ======================

# app/api_views.py
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.authtoken.models import Token

class APILogoutView(APIView):
    """
    API endpoint for logging out a user by deleting their token.
    """
    permission_classes = [IsAuthenticated]

    def post(self, request):
        # Delete the token to logout
        try:
            token = Token.objects.get(user=request.user)
            token.delete()
            return Response({"detail": "Logged out successfully"}, status=status.HTTP_200_OK)
        except Token.DoesNotExist:
            return Response({"detail": "Token not found"}, status=status.HTTP_400_BAD_REQUEST)
