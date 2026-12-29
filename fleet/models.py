from django.db import models

# Create your models here.

class Manufacturer(models.Model):
    name = models.CharField(max_length=100, unique=True)
    country = models.CharField(max_length=100)
    year_founded = models.PositiveIntegerField()

    def __str__(self):
        return self.name

class AircraftModel(models.Model):
    class Category(models.TextChoices):
        PASSENGER="passenger","Passenger"
        FREIGHTER="freighter","Freighter"
    class EngineType(models.TextChoices):
        TURBOFAN="turbofan","Turbofan"
    manufacturer=models.ForeignKey(Manufacturer, on_delete=models.PROTECT)
    name=models.CharField(max_length=50, unique=True)
    family=models.CharField(max_length=50, blank=True)
    icao_code=models.CharField(max_length=4, blank=True)
    iata_code=models.CharField(max_length=3, blank=True)
    engine_manufacturer=models.CharField(max_length=100, blank=True)
    engine_model=models.CharField(max_length=100, blank=True)
    category=models.CharField(max_length=12, choices=Category.choices)
    engine_type=models.CharField(max_length=20, choices=EngineType.choices)
    first_flight=models.DateField(null=True, blank=True)
    introduction_date=models.DateField(null=True, blank=True)
    history=models.TextField(blank=True)
    length_m=models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    wingspan_m=models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    height_m=models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    fuselage_diameter_m=models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    wing_area_m2=models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    max_thrust_kn=models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    max_mach=models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    typical_passengers=models.PositiveIntegerField(null=True, blank=True)
    max_passengers=models.PositiveIntegerField(null=True, blank=True)
    no_of_engines=models.PositiveIntegerField(null=True, blank=True)
    cruise_speed_kmph=models.PositiveIntegerField(null=True, blank=True)
    max_range_km=models.PositiveIntegerField(null=True, blank=True)
    service_ceiling_ft=models.PositiveIntegerField(null=True, blank=True)
    mtow_kg=models.PositiveIntegerField(null=True, blank=True)
    mlw_kg=models.PositiveIntegerField(null=True, blank=True)
    fuel_capacity_l=models.PositiveIntegerField(null=True, blank=True)

    def __str__(self):
        return self.name

class Airline(models.Model):
    name=models.CharField(max_length=100, unique=True)
    country=models.CharField(max_length=100)
    ownership=models.TextField(blank=True)
    year_founded=models.PositiveIntegerField()

    def __str__(self):
        return self.name

class Aircraft(models.Model):
    tail_code=models.CharField(max_length=10, unique=True)
    airline=models.ForeignKey(Airline, on_delete=models.CASCADE)
    model=models.ForeignKey(AircraftModel, on_delete=models.CASCADE)
    year_delivered=models.PositiveIntegerField(null=True, blank=True)
    first_flight=models.DateField(null=True, blank=True)
    additional_info=models.TextField(blank=True)

    class Meta:
        verbose_name_plural = 'aircraft'

    def __str__(self):
        return self.tail_code


