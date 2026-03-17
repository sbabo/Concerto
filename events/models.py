from django.db import models

from artists.models import Artist

# Create your models here.
class Venue(models.Model):
    name = models.CharField(max_length=100)
    city = models.CharField(max_length=50)
    capacity = models.IntegerField()
    def __str__(self):
        return self.name + " - " + self.city
    
class Event(models.Model):
    title = models.CharField(max_length=100)
    artist = models.ForeignKey(Artist, on_delete=models.CASCADE)
    venue = models.ForeignKey(Venue, on_delete=models.CASCADE)
    date = models.DateTimeField()
    price = models.DecimalField(max_digits=6, decimal_places=2)
    def __str__(self):
        return self.title + " - " + self.artist.name + " - " + self.venue.name