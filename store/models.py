from django.db import models


class Product(models.Model):

    name = models.CharField(max_length=100)

    price = models.IntegerField()

    description = models.TextField()

    image = models.URLField(default="")

    def __str__(self):

        return self.name


class Order(models.Model):

    product_name = models.CharField(max_length=200)

    product_price = models.IntegerField()

    quantity = models.IntegerField()

    address = models.TextField()

    def __str__(self):

        return self.product_name