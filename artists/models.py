from django.db import models

# Create your models here.
class Artist(models.Model):
    name = models.CharField(max_length=100)
    genre = models.CharField(max_length=50)
    bio = models.TextField()
    image_url = models.URLField(blank=True, null=True)

    def __str__(self):
        return self.name