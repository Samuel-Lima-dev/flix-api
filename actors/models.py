from django.db import models

class Nationality(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name
    
class Actor(models.Model):
    name = models.CharField(max_length=200)
    nationality = models.ForeignKey(Nationality, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return self.name