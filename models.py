from django.db import models

# Create your models here.

class Mascota(models.Model):
    nombre = models.CharField(max_length=255)
    especie = models.CharField(max_length=50)
    raza = models.CharField(max_length=50)
    edad = models.CharField(max_length=2)
    descripcion = models.CharField(max_length=255)