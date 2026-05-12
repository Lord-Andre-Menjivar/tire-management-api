from django.db import models


# Tabla de vehículos
class Vehicle(models.Model):

    plate = models.CharField(max_length=20)
    brand = models.CharField(max_length=100)
    model = models.CharField(max_length=100)
    year = models.IntegerField()

    def __str__(self):
        return self.plate


# Tabla de neumáticos
class Tire(models.Model):

    brand = models.CharField(max_length=100)
    kilometers = models.IntegerField()
    status = models.CharField(max_length=50)
    position = models.CharField(max_length=50)

    # relación con vehículo
    vehicle = models.ForeignKey(
        Vehicle,
        on_delete=models.CASCADE,
        related_name='tires',
        null=True,
        blank=True
    )

    def __str__(self):
        return self.brand