from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import status

from .models import Tire, Vehicle
from .serializers import (
    TireSerializer,
    VehicleSerializer
)


# GET y POST
@api_view(['GET', 'POST'])
def tire_list(request):

    # GET → consultar todos
    if request.method == 'GET':

        tires = Tire.objects.all()

        serializer = TireSerializer(
            tires,
            many=True
        )

        return Response(serializer.data)

    # POST → crear neumático
    elif request.method == 'POST':

        serializer = TireSerializer(
            data=request.data
        )

        if serializer.is_valid():

            serializer.save()

            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


# GET uno, PUT y DELETE
@api_view(['GET', 'PUT', 'DELETE'])
def tire_detail(request, pk):

    try:
        tire = Tire.objects.get(pk=pk)

    except Tire.DoesNotExist:

        return Response(
            {'error': 'Tire not found'},
            status=status.HTTP_404_NOT_FOUND
        )

    # GET
    if request.method == 'GET':

        serializer = TireSerializer(tire)

        return Response(serializer.data)

    # PUT
    elif request.method == 'PUT':

        serializer = TireSerializer(
            tire,
            data=request.data
        )

        if serializer.is_valid():

            serializer.save()

            return Response(serializer.data)

        return Response(serializer.errors)

    # DELETE
    elif request.method == 'DELETE':

        tire.delete()

        return Response(
            {'message': 'Tire deleted'},
            status=status.HTTP_204_NO_CONTENT
        )


# GET vehículos
@api_view(['GET'])
def vehicle_list(request):

    vehicles = Vehicle.objects.all()

    serializer = VehicleSerializer(
        vehicles,
        many=True
    )

    return Response(serializer.data)