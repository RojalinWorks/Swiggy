from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def Chacolate(request):
        return  HttpResponse("<h1>Chocolate is a food product made from roasted and ground cacao seeds. It is typically sweetened and used in a variety of desserts and confections.</h1>")

def Icecream(request):
        return HttpResponse("<h1>Ice cream is a frozen dessert made from dairy products, such as milk and cream, combined with sweeteners and flavorings. It is typically churned while freezing to create a smooth texture.</h1>")