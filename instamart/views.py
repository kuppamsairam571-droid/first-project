from django.shortcuts import render
from django.http import HttpResponse
def grocery(request):
    return HttpResponse('chocolates')
def shampoo(request):
    return HttpResponse('dove')
def soap(request):
    return HttpResponse('cetaphil')

# Create your views here.
