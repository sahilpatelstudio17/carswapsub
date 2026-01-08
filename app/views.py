from datetime import date
import email
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import authenticate, login

from django.shortcuts import render, redirect
from django.contrib import messages

from .models import Car, SubscriptionBooking, SubscriptionPlan, SwapHistory, UserSubscription
from .forms import ContactUsForm, SubscriptionPlanForm
from django.contrib.auth.models import User



#signup view
def signupview(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirm_password")
        firstname = request.POST.get("firstname")
        lastname = request.POST.get("lastname")
        email = request.POST.get("email")

    
        #  Check if passwords match
        if password != confirm_password:
            messages.error(request, " Passwords do not match")
            return render(request, "signup.html")

        #  Check if username already exists
        if User.objects.filter(username=username).exists():
            messages.error(request, " Username already exists")
            return render(request, "signup.html")
        # check if firstname and lastname not same
        if firstname.lower() == lastname.lower():
            messages.error(request,"First name and last name cannot be the same")
            return render(request,"signup.html")
        #  Check if email already exists (optional)
        if User.objects.filter(email=email).exists():
            messages.error(request, " Email already registered")
            return render(request, "signup.html")
        
         #  Create the user
        user = User.objects.create_user(username=username, email=email, password=password)
        user.save()
        messages.success(request, " Account created successfully! Please login.")
        return redirect("login")  # redirect to login page

    #get request
    return render(request,"signup.html")


"""
        User.objects.create_user(
            username=username,
            password=password
        )

        return redirect("login")

    return render(request, "signup.html")
"""
def loginview(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password)
        if user is not None: #check if user exists first
            login(request,user)
            if user.is_staff:
                login(request,user)
                return redirect('/admin/')
            else:
                login(request,user)
                return redirect('subscriptionmodel')
        else:
            # authentication failed
            messages.error(request, "❌ Invalid username or password")
    #always render login page if get or login fails
    return render(request,"login.html")


"""if user.is_staff:
            login(request, user)
            return redirect('/admin/')
        elif user is not None:
                login(request, user)
                return redirect("subscriptionmodel")
            
        else:
            messages.error(request, "❌ Invalid username or password")
            #return render(request, "login", {"error": "Invalid login"})

    return render(request, "login.html")
"""
from django.shortcuts import render
from .models import SubscriptionPlan

def subscriptionplans(request):
    plans = SubscriptionPlan.objects.filter(active=True)  # example filter
    return render(request, 'subscriptionmodel.html', {'plans': plans})

def basic(request):
        user = authenticate(request, SubscriptionPlan)

        if user is not None:
            login(request, user)
            return redirect("car_list")
        else:
            return render(request, "basic.html")

def index(request):
    # Show some default cars, e.g., all or basic only
    cars = Car.objects.all() # or all(), or any logic
    return render(request, 'index.html', {'cars': cars})



def subscriptionmodel(request):
    return render(request, 'subscriptionmodel.html')


def add_subscription_plan(request):
    # Simple view to add a SubscriptionPlan via web form
    if request.method == 'POST':
        form = SubscriptionPlanForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Subscription plan added successfully.')
            return redirect('subscription_plans')
    else:
        form = SubscriptionPlanForm()
    return render(request, 'subscription_add.html', {'form': form})

from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import SubscriptionPlan, UserSubscription

@login_required
def payment(request):
    plan_type = request.GET.get("subscription")  # basic / premium / luxury

    if not plan_type:
        return redirect("car_list")

    if request.method == "POST":
        # 1️ get plan object
        plan = SubscriptionPlan.objects.get(plan_type=plan_type)

        # 2️ create or update user subscription
        user_subscription, created = UserSubscription.objects.get_or_create(
            user=request.user,
            defaults={"plan": plan}
        )

        # 3️⃣ if user already had subscription → update plan
        if not created:
            user_subscription.plan = plan
            user_subscription.is_active = True
            user_subscription.save()

        # 4️⃣ redirect to cars
        return redirect(f"/cars/?subscription={plan_type}")

    return render(request, "payment.html", {"plan": plan_type})

# app/views.py
def services(request):
    return render(request, 'services.html')

def client(request):
    return render(request, 'client.html')

def gallery(request):
    return render(request, 'gallery.html')


def subscription(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        phonenumber = request.POST.get("phonenumber")
        subscription_type = request.POST.get("subscription_type")

        # ✅ SAVE USER FORM DATA (NOT SubscriptionPlan)
        SubscriptionBooking.objects.create(
            name=name,
            email=email,
            phonenumber=phonenumber,
            subscription_type=subscription_type
        )

        # OPTIONAL: If user is logged in, assign plan
        if request.user.is_authenticated:
            plan = SubscriptionPlan.objects.get(plan_type=subscription_type)
            UserSubscription.objects.update_or_create(
                user=request.user,
                defaults={"plan": plan, "is_active": True}
            )
         # 👉 REDIRECT WITH SUBSCRIPTION TYPE
       # return redirect(
        #                reverse('car_list') + f"?subscription={subscription_type}"
        #)
        return redirect("car_list")

    return render(request, "subscription.html")

def about(request):
    return render(request, 'about.html')

def contact(request):
    if request.method == "POST":
        form = ContactUsForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Your message was sent successfully!")
            return redirect('contact')
    else:
        form = ContactUsForm()
    return render(request, 'contact.html', {'form': form})

from django.urls import reverse


def car_list(request):
    # Get subscription from URL parameter
    subscription = request.GET.get('subscription', 'basic')  # default to basic

    subscription = subscription.lower()  # normalize to lowercase

    # Filter cars based on subscription
    if subscription == 'basic':
        cars= Car.objects.filter(subscription_plan__plan_type='basic',is_available=True)  # double underscore for FK lookup
        #cars = Car.objects.filter(SubscriptionPlan='basic')
    elif subscription == 'premium':
    # Show only basic or premium cars
        cars = Car.objects.filter(subscription_plan__plan_type__in=['basic', 'premium'],is_available=True)
    elif subscription == 'luxury':
        cars = Car.objects.filter(is_available=True)
    else:
        cars = Car.objects.none()
    
    if cars.exists():
        first_car = cars.first()
        checkout_ur1 = reverse('checkout_car', args=[first_car.id])
        checkout_ur2 = reverse('checkout_car', kwargs={'car_id': first_car.id})
        print(checkout_ur1)

    return render(request, "car_list.html", {"cars": cars, "subscription": subscription})



"""
from django.utils import timezone

def choose_car(request, car_id):
    new_car = get_object_or_404(Car, id=car_id)

    if not new_car.is_available:
        return render(request, 'car_list.html', {
            'cars': Car.objects.filter(is_available=True),
            'error': 'Car not available!'
        })

    # Check if user has an active subscription
    try:
        old_sub = Subscription.objects.get(user=request.user, active=True)
        old_car = old_sub.car
        # Deactivate old subscription and free old car
        old_sub.active = False
        old_sub.save()
        old_car.is_available = True
        old_car.save()

        # Create swap history record
        SwapHistory.objects.create(
            user=request.user,
            previous_car=old_car,
            new_car=new_car,
            swap_date=timezone.now()
        )
    except Subscription.DoesNotExist:
        old_car = None  # No previous car, first subscription

    # Create new subscription
    Subscription.objects.create(user=request.user, car=new_car, active=True)
    new_car.is_available = False
    new_car.save()

    return redirect('purchaseoption')

"""

from django.shortcuts import get_object_or_404, redirect

from django.shortcuts import get_object_or_404, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import Car, UserSubscription, SubscriptionBooking




def checkout_car(request,car_id):
    
     # 🔒 Check if user already has a booking
    if SubscriptionBooking.objects.filter(user=request.user).exists():
        messages.error(
            request,
            "You already have an active booking. You cannot book another car."
        )
        return redirect('car_list')  # or index

    car = get_object_or_404(Car, id=car_id , is_available=True)

    if request.method == "POST":
        full_name = request.POST.get('full_name')
        phone = request.POST.get('phone')
        email = request.POST.get('email')
        license_details = request.POST.get('license')

        SubscriptionBooking.objects.create(
            user=request.user,
            car=car,
            subscription_plan=car.subscription_plan,
            full_name=full_name,
            phone=phone,
            email=email,
            license_details=license_details
        )
        car.is_available = False
        car.save()
        messages.success(request, "Car booked successfully!")
        return redirect('index')
        
    return render(request,'chackout.html', {'car':car})
    #return render(request, "app/checkout.html", context)
    
    
   


"""
# views.py
from django.shortcuts import render, redirect, get_object_or_404
from .models import Car, Subscription, SwapHistory

def choose_or_swap_car(request):
    subscription = Subscription.objects.get(user=request.user)
    cars = Car.objects.filter(subscription_plan=subscription.plan, status="available")

    if request.method == "POST":
        car_id = request.POST.get("car_id")
        selected_car = get_object_or_404(Car, id=car_id)

        old_car = None

        # If user already has a car → return it
        if subscription.active_car:
            old_car = subscription.active_car
            old_car.status = "available"
            old_car.save()

        # assign new car
        selected_car.status = "rented"
        selected_car.save()

        subscription.active_car = selected_car
        subscription.save()

        # Save Swap History
        SwapHistory.objects.create(
            user=request.user,
            previous_car=old_car.name if old_car else None,
            new_car=selected_car.name
        )

        return redirect("inndex")  # your dashboard page

    return render(request, "swap_car.html", {"cars": cars, "subscription": subscription})"""

from datetime import date, timedelta

def swap_confirm(request, car_id):
    user = request.user
    new_car = Car.objects.get(id=car_id)
    subscription = UserSubscription.objects.filter(user=user, active=True).first()

    # Check if previous swap happened within 30 days
    if subscription.last_swap_date and (date.today() - subscription.last_swap_date).days < 30:
        return render(request,"swap_not_allowed.html",
                      {"message":"You can only swap once every 30 days."})

    old_car = subscription.car
    old_car.status = "Available"
    old_car.save()

    # Save history
    SwapHistory.objects.create(
        user=user,
        old_car=old_car,
        new_car=new_car,
        plan=subscription.plan
    )

    subscription.car = new_car
    subscription.last_swap_date = date.today()
    subscription.save()

    new_car.status = "Rented"
    new_car.save()

    return redirect("profile_page")


def swap_car_list(request, plan):
    subscription = UserSubscription.objects.get(user=request.user, active=True)
    user_plan = subscription.plan

    allowed_plans = {
        "Basic": ["Basic"],
        "Premium": ["Premium", "Basic"],  
        "Luxury": ["Luxury", "Premium", "Basic"]
    }

    if plan not in allowed_plans[user_plan]:
        return render(request,"swap_not_allowed.html",
                      {"message":"Upgrade required to access this plan."})

    cars = Car.objects.filter(subscription_type=plan, status="Available")
    return render(request,"swap_list.html",{"cars": cars, "plan":plan})


# Profile Page View
@login_required(login_url='login')
def profile_page(request):
    """Display user profile with booking details"""
    user = request.user
    
    # Get all user's bookings
    bookings = SubscriptionBooking.objects.filter(user=user).order_by('-booking_date')
    
    # Get current/active booking
    current_booking = bookings.filter(status='Pending').first() or bookings.first()
    
    # Get user subscription
    user_subscription = UserSubscription.objects.filter(user=user).first()
    
    context = {
        'user': user,
        'bookings': bookings,
        'current_booking': current_booking,
        'user_subscription': user_subscription,
    }
    
    return render(request, 'profile.html', context)
