from django.db import models

# Create your models here.
class student(models.Model):
    name=models.CharField(max_length=150)
    age=models.PositiveIntegerField()
    phone=models.BigIntegerField()
    address=models.CharField(max_length=150)
    marks=models.IntegerField()


    def __str__(self):
        return self.name