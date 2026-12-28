from django.contrib import admin

# Register your models here.
from .models import Manufacturer
from .models import AircraftModel
from .models import Airline
from .models import Aircraft

admin.site.register(Manufacturer)
admin.site.register(AircraftModel)
admin.site.register(Airline)
admin.site.register(Aircraft)