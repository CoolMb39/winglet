from django.shortcuts import render
from django.http import HttpResponse
from .models import Aircraft

def aircraft_list(request):
    aircraft = Aircraft.objects.all()
    lines=[f"{aircraft.tail_code} | {aircraft.airline} | {aircraft.model}" for aircraft in aircraft]
    return HttpResponse("<br>".join(lines))
