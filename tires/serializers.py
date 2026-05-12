from rest_framework import serializers
from .models import Tire, Vehicle


# Serializer de neumáticos
class TireSerializer(serializers.ModelSerializer):

    class Meta:
        model = Tire
        fields = '__all__'


# Serializer de vehículos
class VehicleSerializer(serializers.ModelSerializer):

    tires = TireSerializer(
        many=True,
        read_only=True
    )

    class Meta:
        model = Vehicle
        fields = '__all__'