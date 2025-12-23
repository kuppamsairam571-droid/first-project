from django.shortcuts import render
from django.http import HttpResponse
def biryani(request):
    return HttpResponse('chicken biryani')
def fry(request):
    return HttpResponse('fish fry')
def cooldrink(request):
    return HttpResponse('thumpsup')

# Create your views here.
