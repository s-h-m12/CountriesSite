from django.db import models

class Countries(models.Model):
    name = models.CharField(max_length=100)
    capital = models.CharField(max_length=100)
    continent = models.CharField(max_length=100)
    population = models.IntegerField()
    area = models.FloatField()
