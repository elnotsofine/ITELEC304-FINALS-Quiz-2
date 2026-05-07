from django.db import models

# Create your models here.
from django.db import models


# Parent class
class Vehicle(models.Model):
    brand = models.CharField(max_length=100)
    price = models.FloatField()

    def vehicle_info(self):
        return f"Car Name: {self.brand} Costs {self.price}"


# Child class: Car
class Car(Vehicle):
    doors = models.IntegerField()

    def vehicle_info(self):
        return f"{self.brand} Car with {self.doors} doors costs {self.price}"


# Child class: Motorcycle
class Motorcycle(Vehicle):
    helmet_included = models.BooleanField(default=False)

    def vehicle_info(self):
        helmet_status = "with helmet" if self.helmet_included else "without helmet"
        return f"{self.brand} Motorcycle {helmet_status} costs {self.price}"