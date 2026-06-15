from django.db import models

class Emergency(models.Model):
    type = models.CharField(max_length=20, choices=[
        ('ambulance', 'Ambulance Request'),
        ('medical', 'Medical Help'),
        ('missing', 'Missing Person'),
        ('complaint', 'Complaint'),
    ])
    description = models.TextField()
    location = models.CharField(max_length=200, blank=True)
    contact_info = models.CharField(max_length=100)
    priority = models.CharField(max_length=10, choices=[
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High'),
        ('critical', 'Critical'),
    ], default='medium')
    status = models.CharField(max_length=20, choices=[
        ('pending', 'Pending'),
        ('in_progress', 'In Progress'),
        ('resolved', 'Resolved'),
    ], default='pending')
    created_at = models.DateTimeField(auto_now_add=True)
    image = models.ImageField(upload_to='emergencies/', blank=True)

    def __str__(self):
        return f"{self.type} - {self.status}"
