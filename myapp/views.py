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


@api_view(["POST"])
def add_category(request,id):
    print(request.data)
    category_obj = Category.objects.get(id = id)
    CategorySerializer_obj = CategorySerializer(data=request.data)
    if CategorySerializer_obj.is_valid():
        CategorySerializer_obj.save()
        return Response("Food saved")
    return Response(CategorySerializer_obj.errors)


@api_view(["DELETE"])
def delete_food(request,id):
    food_obj = Food.objects.get(id = id )
    food_obj.delete()
    return Response("Food deleted")

@api_view(["DELETE"])
def delete_category(request,id):
    category_obj = Category.objects.get(id = id)
    category_obj.delete()
    return Response("category deleted")

@api_view(["PUT"])
def update_food(request,id):
    print(request.data)
    food_obj = Food.objects.get(id = id)
    FoodSerializer_obj = FoodSerializer(data=request.data,instance=food_obj,partial=True)
    if FoodSerializer_obj.is_valid():
        FoodSerializer_obj.save()
        return Response("Food updated")
    return Response(FoodSerializer_obj.errors)

@api_view(["PUT"])
def update_category(request,id):
    print(request.data)
    Category_obj = Food.objects.get(id = id)
    CategorySerializer_obj = CategorySerializer(data=request.data,instance=food_obj,partial=True)
    if CategorySerializer_obj.is_valid():
        CategorySerializer_obj.save()
        return Response("category updated")
    return Response(CategorySerializer_obj.errors)

