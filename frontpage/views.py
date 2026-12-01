from django.shortcuts import render,redirect,get_object_or_404
from django.http import HttpResponse
from item_app.models import Item, Category


def index(request):
    return render(request,'index.html')

def men(request):
    ItemQueryobjects = Item.objects.select_related('Category').filter(Category_id=1)
    itemlist = list(ItemQueryobjects)
    
    return render(request,'product.html',{'itemlist':itemlist})

