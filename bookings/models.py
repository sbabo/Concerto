from django.db import models
from django.contrib.auth import get_user_model

from events.models import Event

User = get_user_model()

# Create your models here.
class Booking(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    event = models.ForeignKey(Event, on_delete=models.CASCADE)
    seats = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)