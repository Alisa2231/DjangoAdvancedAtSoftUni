from rest_framework import serializers

from garage_api.models import Manufacturer, Car, Part


class ManufacturerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Manufacturer
        fields = '__all__'

class CarSerializer(serializers.ModelSerializer):
    class Meta:
        model = Car
        fields = '__all__'

class PartSerializer(serializers.ModelSerializer):
    class Meta:
        model = Part
        fields = '__all__'

class ManufacturerWithCarsSerializer(serializers.ModelSerializer):
    cars = CarSerializer(many=True, read_only=True)
    class Meta:
        model = Manufacturer
        fields = '__all__'

class ManufacturerWithPartsSerializer(serializers.ModelSerializer):
    parts = PartSerializer(many=True, read_only=True)
    class Meta:
        model = Manufacturer
        fields = '__all__'