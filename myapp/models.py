from django.db import models

# Create your models here.

class Category(models.Model):
    Category_name = models.CharField(max_length=200,unique=True)
