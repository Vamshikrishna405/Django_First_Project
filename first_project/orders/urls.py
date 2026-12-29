from django.contrib import admin
from django.urls import path,include
from .views import orders,orders_home

urlpatterns = [
    path('',orders),
    path('orders_list/',orders_home),
]