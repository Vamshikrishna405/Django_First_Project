from django.contrib import admin
from django.urls import path
from .views import product_home,new_sale,tshirt,watches,shoes,product_home_new

urlpatterns = [
    path('',product_home,name='product'),
    path('sale/',new_sale),
    path('tshirt/',tshirt),
    path('watch/',watches),
    path('shoes/',shoes),
    path('avengerssale/',product_home_new)
]