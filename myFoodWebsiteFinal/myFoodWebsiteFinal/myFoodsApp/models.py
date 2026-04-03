from django.db import models

class Starter(models.Model):
    name = models.CharField(max_length=100)
    product_id = models.CharField(max_length=100, unique=True)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to='starters/')

    def __str__(self):
        return self.name

class MainCourse(models.Model):
    name = models.CharField(max_length=100)
    product_id = models.CharField(max_length=100, unique=True)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to='main_courses/')

    def __str__(self):
        return self.name

class Dessert(models.Model):
    name = models.CharField(max_length=100)
    product_id = models.CharField(max_length=100, unique=True)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to='desserts/')

    def __str__(self):
        return self.name