from rest_framework import serializers
from .models import Category,Food


class CategorySerializer(serializers.ModelSerializer):
    class meta :
        model = Category
        field = "__all__"