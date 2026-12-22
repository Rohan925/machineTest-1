from django.db import models

# Create your models here.

class Category(models.Model):
    Category_name = models.CharField(max_length=200,unique=True)


class Food(models.Model):
    food_name = models.CharField(max_length=200)
    food_price = models.IntegerField()
    food_category = models.ForeignKey(Category,on_delete=models.CASCADE)
    food_image = models.ImageField()