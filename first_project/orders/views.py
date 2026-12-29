from django.shortcuts import render
from django.http import HttpResponse

def orders (request):
    return HttpResponse('<h1> welcome to yours orders home page.....</h1>',content_type = 'text/html')

def orders_home (request):
    return render(request,'list.html')
