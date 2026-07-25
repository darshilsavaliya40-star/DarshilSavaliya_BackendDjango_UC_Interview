from django.db import models

# Create your models here.

class Pokemon(models.Model):
    name = models.CharField(max_length=100)
    level = models.IntegerField()

class TeamPokemon(models.Model):
    name = models.CharField(max_length=100)
    image = models.URLField()
    pokemon_type = models.CharField(max_length=100)
    date_added = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name