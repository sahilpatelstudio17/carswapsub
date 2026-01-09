from django.urls import path
from .views import (
    index, signupview, loginview, logoutview,
     payment, car_list,
    checkout_car, profile_page, subscriptionplans,
    client, about, services, contact)

urlpatterns = [
    
    path('', index, name='index'),
    path("signup/", signupview, name="signup"),
    path("login/", loginview, name="login"),
    path("logout/", logoutview, name="logout"),
    path("payment/", payment, name="payment"),
    path("cars/", car_list, name="car_list"),
    path("checkout/<int:car_id>/", checkout_car, name="checkout_car"),
    path("profile/", profile_page, name="profile_page"),
    path("client/", client, name="client"),
    path("about/", about, name="about"),
    path("services/", services, name="services"),
    path('plans/', subscriptionplans, name='subscription_plans'),
    # legacy/alias route used across templates and views
    path('subscriptions/', subscriptionplans, name='subscriptionmodel'),
    path("contact/", contact, name="contact"), 
    path('payment/', payment, name='payment'),
 
    # path('basic', basic, name='basic'),
    # path('gallery/', gallery, name='gallery'), 
    # path('subscription/', subscription, name='subscription'),
    # path('plans/add/', add_subscription_plan, name='subscription_add'),
    # path('profile/', profile_page, name='profile_page'),
    # path('confirm_swap/', confirm_swap, name='confirm_swap'),
    # path('swap_car_list/<str:plan>/', swap_car_list, name='swap_car_list'),

]

