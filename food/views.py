from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def Biriyani(request):
        return HttpResponse("<h1>Biriyani is a South Asian mixed rice dish made with spices, rice, and meat or vegetables.</h1>")
def Pizza(request):
        return HttpResponse("<h1>Pizza is a savory dish of Italian origin consisting of a usually round, flattened base of leavened wheat-based dough topped with tomatoes, cheese, and often various other ingredients.</h1>")