from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path
from app import views

urlpatterns = [
    path('', views.index, name='index'),
    path('signup',views.signupview,name='signup'),
    path('login/',views.loginview,name='login'),
    path('basic', views.basic, name='basic'),
    path('payment/', views.payment, name="payment"),
    path('checkout_car/<int:car_id>/', views.checkout_car, name='checkout_car'),
    path('subscriptionmodel', views.subscriptionmodel, name='subscriptionmodel'),
    path('about/', views.about, name='about'),
    path('client/', views.client, name='client'),
    path('contact/', views.contact, name='contact'),
    path('gallery/', views.gallery, name='gallery'),
    path('services/', views.services, name='services'),
    path('cars/', views.car_list, name='car_list'), 
    path('subscription/', views.subscription, name='subscription'),
    path('plans/', views.subscriptionplans, name='subscription_plans'),
    path('plans/add/', views.add_subscription_plan, name='subscription_add'),
    path("book-car/<int:car_id>/", views.book_car, name="book_car"),

    ]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)




