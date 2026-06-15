from django.db import models

class Location(models.Model):
    name = models.CharField(max_length=100)
    type = models.CharField(max_length=20, choices=[
        ('aarti', 'Aarti Location'),
        ('medical', 'Medical Camp'),
        ('safe_zone', 'Safe Zone'),
        ('police', 'Police Desk'),
        ('accommodation', 'Accommodation'),
    ])
    latitude = models.FloatField()
    longitude = models.FloatField()
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.name} ({self.type})"
