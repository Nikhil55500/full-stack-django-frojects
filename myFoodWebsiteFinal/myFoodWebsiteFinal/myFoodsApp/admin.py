# file: your_app/admin.py
from django.contrib import admin
from .models import Starter, MainCourse, Dessert

admin.site.register(Starter)
admin.site.register(MainCourse)
admin.site.register(Dessert)
