from django.db import models

class Accommodation(models.Model):
    name = models.CharField(max_length=100)
    type = models.CharField(max_length=20, choices=[
        ('hotel', 'Hotel'),
        ('tent', 'Tent'),
        ('dharamshala', 'Dharamshala'),
        ('flat', 'Flat'),
        ('dormitory', 'Dormitory'),
    ])
    address = models.TextField()
    capacity = models.IntegerField()
    available = models.IntegerField()
    price_per_night = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    image = models.ImageField(upload_to='accommodation/', blank=True)

    def __str__(self):
        return f"{self.name} ({self.type})"


class Booking(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('cancelled', 'Cancelled'),
    ]

    accommodation = models.ForeignKey(Accommodation, on_delete=models.CASCADE, related_name='bookings')
    name = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=30)
    check_in = models.DateField()
    check_out = models.DateField()
    guests = models.IntegerField(default=1)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Booking {self.id} - {self.accommodation.name} for {self.name}"
