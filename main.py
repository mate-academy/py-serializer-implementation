from rest_framework.renderers import JSONRenderer
from rest_framework.utils import json

from car.models import Car
from car.serializers import CarSerializer


def serialize_car_object(car: Car) -> bytes:
    serializer = CarSerializer(car)
    return JSONRenderer().render(serializer.data)


def deserialize_car_object(car_json: bytes) -> Car:
    data = json.loads(car_json)
    serializer = CarSerializer(data=data)
    serializer.is_valid(raise_exception=True)
    return Car(**serializer.validated_data)
