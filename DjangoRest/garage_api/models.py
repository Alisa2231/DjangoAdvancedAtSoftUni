from django.core.validators import MinValueValidator, MaxValueValidator
from django.db import models

class Manufacturer(models.Model):
    name = models.CharField(max_length=100)
    country = models.CharField(max_length=100)

class Car(models.Model):
    model = models.CharField(max_length=100)
    year = models.PositiveIntegerField(validators=[MinValueValidator(1900), MaxValueValidator(2027)])
    vin = models.CharField(max_length=100, null=True, blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0)], default=0)
    manufacturer = models.ForeignKey(Manufacturer, on_delete=models.CASCADE, related_name='cars')

class Part(models.Model):
    name = models.CharField(max_length=100)
    serial_number = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=7, decimal_places=2, validators=[MinValueValidator(0)], default=0)
    manufacturer = models.ForeignKey(Manufacturer, on_delete=models.CASCADE, related_name='parts')
    cars = models.ManyToManyField(Car)