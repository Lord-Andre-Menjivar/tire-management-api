from django.urls import path
from .views import (
    tire_list,
    tire_detail,
    vehicle_list
)

urlpatterns = [

    # GET y POST
    path('', tire_list),

    # PUT y DELETE
    path('<int:pk>/', tire_detail),

    # GET vehículos
    path('vehicles/', vehicle_list)
]

