from django.shortcuts import render
# from django.http import HttpResponse
import requests 
from .models import Product
from django.contrib.auth.decorators import login_required

@login_required(login_url='login')
def product_home(request):
    products = Product.objects.all()
    data = {'products':products}
    return render(request,'products.html',data)




# def product_home(request):
#     url = "https://dummyjson.com/products/category/mens-shirts"
#     response = requests.get(url,timeout=10)
#     response.raise_for_status()
#     data = response.json()
#     # items =[]
#     # p={'product':items}
#     return render(request,'products.html',data)


# def product_home(request):
#     # 
#     #  {'name':'black Tshirt','brand':'rare rabbit','price':2500}
#     # items =['tshirt','jeans','hoodie','jacket','sneaker']
#     items =[{'name':'black Tshirt','brand':'rare rabbit','price':1500},
#             {'name':'black trouser','brand':'levis','price':4500},
#             {'name':'brown Jacket','brand':'v2','price':3500}]
#     p={'product':items}
#     # return render(request,'product.html',d
#     return render(request,'product.html',p)


def new_sale(request):
    return render(request,'sales.html')

def tshirt(request):
    return render(request,'tshirt.html')

def watches(request):
    return render(request, 'watch.html')

def shoes(request):
    return render(request,'shoes.html')



def product_home_new(request):

    url = "https://sandbox.mockerito.com/ecommerce/api/products"

    response = requests.get(url, timeout=15)

    print("STATUS:", response.status_code)

    data = response.json()

    print("API RESPONSE:", data)

    return render(request, 'bewakoof.html', {
        'product': data if isinstance(data, list)
                   else data.get('products', [])
    })