from django.shortcuts import render
from django.http import HttpResponse
from .models import Aircraft

def aircraft_list(request):
    planes = Aircraft.objects.all()
    
    return render(request, "fleet/aircraft_list.html",{"planes":planes})

def cargo_list(request):
    cplanes= Aircraft.objects.filter(model__category="freighter")
    return render(request, "fleet/cargo_list.html", {"cplanes":cplanes} )
