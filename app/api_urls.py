from django.urls import path
from .api_views import (
    LoginAPI, CarListAPI, CheckoutCarAPI, SwapCarAPI , APISelectSubscription ,APILogoutView , APISignupView
)

urlpatterns = [
    path("login/", LoginAPI.as_view(), name="api_login"),
    path("signup/", APISignupView.as_view(), name="api_signup"),
    path("logout/", APILogoutView.as_view(), name="api_logout"),
    path("cars/", CarListAPI.as_view(), name="api_car_list"),
    path('subscription/select/', APISelectSubscription.as_view(), name='api_subscription_select'),
    path("checkout/<int:car_id>/", CheckoutCarAPI.as_view(), name="api_checkout"),
    path("swap/", SwapCarAPI.as_view(), name="api_swap"),
    path('api/subscription-plans/', APISelectSubscription.as_view(), name='api_subscription_plans'),
    
]






