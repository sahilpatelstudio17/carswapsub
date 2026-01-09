from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User

from .models import (
    Car,
    SubscriptionPlan,
    SubscriptionBooking,
    UserSubscription,
    SwapHistory
)

# ======================
# AUTH VIEWS
# ======================
def signupview(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirm_password")
        email = request.POST.get("email")

        if password != confirm_password:
            messages.error(request, "Passwords do not match")
            return redirect("signup")

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect("signup")

        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already registered")
            return redirect("signup")

        User.objects.create_user(
            username=username,
            password=password,
            email=email
        )

        messages.success(request, "Account created successfully")
        return redirect("login")

    return render(request, "signup.html")


def loginview(request):
    if request.method == "POST":
        user = authenticate(
            username=request.POST.get("username"),
            password=request.POST.get("password")
        )

        if user:
            login(request, user)
            return redirect("subscriptionmodel" , "index")

        messages.error(request, "Invalid username or password")

    return render(request, "login.html")


def logoutview(request):
    logout(request)
    return redirect("index")


# ======================
# SUBSCRIPTION
# ======================
from django.shortcuts import render
from .models import SubscriptionPlan

def subscriptionplans(request):
    plans = SubscriptionPlan.objects.all()
    return render(request, "subscriptionplans.html", {"plans": plans})


@login_required
def payment(request):
    plan_type = request.GET.get("subscription")
    plan = get_object_or_404(SubscriptionPlan, plan_type=plan_type)

    if request.method == "POST":
        UserSubscription.objects.update_or_create(
            user=request.user,
            defaults={"plan": plan, "is_active": True}
        )
        return redirect("car_list")

    return render(request, "payment.html", {"plan": plan})


# ======================
# CAR LIST
# ======================
@login_required
def car_list(request):
    subscription = UserSubscription.objects.filter(
        user=request.user,
        is_active=True
    ).select_related("plan").first()

    if not subscription:
        messages.error(request, "No active subscription found")
        return redirect("subscriptionmodel")

    cars = Car.objects.filter(
        subscription_plan=subscription.plan,
        is_available=True
    )

    return render(request, "car_list.html", {
        "cars": cars,
        "subscription": subscription.plan.plan_type
    })


# ======================
# CHECKOUT
# ======================
@login_required
def checkout_car(request, car_id):

    if SubscriptionBooking.objects.filter(
        user=request.user,
        status="Pending"
    ).exists():
        messages.error(request, "You already have an active booking")
        return redirect("car_list")

    car = get_object_or_404(Car, id=car_id, is_available=True)

    subscription = UserSubscription.objects.filter(
        user=request.user,
        is_active=True
    ).select_related("plan").first()

    if car.subscription_plan != subscription.plan:
        messages.error(request, "You can only book cars for your subscription plan")
        return redirect("car_list")

    if request.method == "POST":
        SubscriptionBooking.objects.create(
            user=request.user,
            car=car,
            subscription_plan=car.subscription_plan,
            full_name=request.POST.get("full_name"),
            phone=request.POST.get("phone"),
            email=request.POST.get("email"),
            license_details=request.POST.get("license"),
            status="Pending"
        )

        car.is_available = False
        car.save()

        messages.success(request, "Car booked successfully")
        return redirect("profile_page")

    return render(request, "checkout.html", {"car": car})


# ======================
# PROFILE
# ======================
@login_required
def profile_page(request):
    booking = SubscriptionBooking.objects.filter(
        user=request.user
    ).order_by("-booking_date").first()

    subscription = UserSubscription.objects.filter(user=request.user).first()

    return render(request, "profile.html", {
        "booking": booking,
        "subscription": subscription
    })

from django.shortcuts import render
from .models import Car


#add page
def index(request):
    cars = Car.objects.all()  # Get all cars
    return render(request, 'index.html', {'cars': cars})

def client(request):
    return render(request, 'client.html')

def about(request):
    return render(request, 'about.html')

def services(request):
    return render(request, 'services.html')

def contact(request):
    return render(request, 'contact.html')

def basic(request):
    cars = Car.objects.all()  # Get all cars
    return render(request, 'basic.html', {'cars': cars})

def gallery(request):
    cars = Car.objects.all()  # Get all cars
    return render(request, 'gallery.html', {'cars': cars})

def subscription(request):
    cars = Car.objects.all()  # Get all cars
    return render(request, 'subscription.html', {'cars': cars})
