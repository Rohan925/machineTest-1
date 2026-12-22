from django.shortcuts import render
from .models import Food,Category
from .serializers import CategorySerializer,FoodSerializer
from rest_framework.response import Response
from rest_framework.decorators import api_view

# Create your views here.

@api_view(["GET"])
def all_foods(request):
    food_data = Food.objects.all()
    FoodSerializer_obj = FoodSerializer(food_data,many=True)
    food_json_data = FoodSerializer_obj.data
    return Response(food_json_data)

@api_view(["GET"])
def single_food(request,id):
    food_obj = Food.objects.get(id = id )
    FoodSerializer_obj = FoodSerializer(food_obj,many=False)
    food_json_data = FoodSerializer_obj.data
    return Response(food_json_data)
@api_view(["POST"])
def add_food(request,id):
    print(request.data)
    food_obj = Food.objects.get(id = id)
    FoodSerializer_obj = FoodSerializer(data=request.data)
    if FoodSerializer_obj.is_valid():
        FoodSerializer_obj.save()
        return Response("Food saved")
    return Response(FoodSerializer_obj.errors)


