from django.db import models

class Watch(models.Model):
    name = models.CharField(max_length=150)
    brand = models.CharField(max_length=150)
    description = models.CharField(max_length=150)
    price = models.IntegerField()
    stock = models.IntegerField()

    def __str__(self):
        return self.name
