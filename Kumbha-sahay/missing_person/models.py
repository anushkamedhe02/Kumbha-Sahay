from django.db import models
from django.utils import timezone
from django.contrib.auth.models import User

class MissingPerson(models.Model):
    STATUS_CHOICES = [
        ('reported', 'Reported'),
        ('searching', 'Searching'),
        ('found', 'Found'),
        ('closed', 'Case Closed'),
    ]
    
    # Basic Information
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    gender = models.CharField(max_length=10, choices=[('M', 'Male'), ('F', 'Female'), ('Other', 'Other')])
    description = models.TextField(help_text="Physical description, clothes worn, distinguishing marks")
    
    # Contact Information
    reporter_name = models.CharField(max_length=100)
    reporter_phone = models.CharField(max_length=20)
    reporter_email = models.EmailField(null=True, blank=True)
    relationship = models.CharField(max_length=50, help_text="Relationship to missing person (e.g., Father, Mother, Friend)")
    
    # Location Information
    last_seen_location = models.CharField(max_length=200, help_text="Last known location in Nashik")
    last_seen_time = models.DateTimeField(help_text="When was the person last seen?")
    last_seen_description = models.TextField(help_text="Description of circumstances when last seen")
    
    # Image
    photo = models.ImageField(upload_to='missing_persons/', null=True, blank=True, help_text="Recent photo of missing person")
    
    # Additional Details
    identifying_features = models.TextField(null=True, blank=True, help_text="Scars, tattoos, glasses, jewelry, etc.")
    medical_conditions = models.TextField(null=True, blank=True, help_text="Any health conditions or medications")
    behavioral_notes = models.TextField(null=True, blank=True, help_text="Personality traits, likely behavior patterns")
    
    # Status
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='reported')
    found_location = models.CharField(max_length=200, null=True, blank=True)
    found_description = models.TextField(null=True, blank=True, help_text="How and where the person was found")
    
    # Timestamps
    reported_date = models.DateTimeField(auto_now_add=True)
    updated_date = models.DateTimeField(auto_now=True)
    closed_date = models.DateTimeField(null=True, blank=True)
    
    # Admin Notes
    admin_notes = models.TextField(null=True, blank=True)
    volunteer_assigned = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    
    class Meta:
        ordering = ['-reported_date']
        verbose_name_plural = "Missing Persons"
    
    def __str__(self):
        return f"{self.name} - {self.get_status_display()} ({self.reported_date.date()})"
    
    def mark_as_found(self, location, description):
        self.status = 'found'
        self.found_location = location
        self.found_description = description
        self.closed_date = timezone.now()
        self.save()


class MissingPersonInquiry(models.Model):
    """Track inquiries about missing persons"""
    missing_person = models.ForeignKey(MissingPerson, on_delete=models.CASCADE, related_name='inquiries')
    inquirer_name = models.CharField(max_length=100)
    inquirer_phone = models.CharField(max_length=20)
    inquiry_text = models.TextField(help_text="What information do you have about this person?")
    location_spotted = models.CharField(max_length=200, null=True, blank=True, help_text="Where did you see them?")
    spotted_time = models.DateTimeField(null=True, blank=True, help_text="When did you see them?")
    
    created_date = models.DateTimeField(auto_now_add=True)
    follow_up_needed = models.BooleanField(default=False)
    contacted = models.BooleanField(default=False)
    
    class Meta:
        ordering = ['-created_date']
    
    def __str__(self):
        return f"Inquiry about {self.missing_person.name} by {self.inquirer_name}"


class MissingPersonAlert(models.Model):
    """Alert system for missing persons"""
    ALERT_TYPE_CHOICES = [
        ('urgent', 'Urgent - High Priority'),
        ('normal', 'Normal Priority'),
        ('low', 'Low Priority'),
    ]
    
    missing_person = models.ForeignKey(MissingPerson, on_delete=models.CASCADE, related_name='alerts')
    alert_type = models.CharField(max_length=20, choices=ALERT_TYPE_CHOICES, default='normal')
    title = models.CharField(max_length=200)
    message = models.TextField()
    broadcast_to_volunteers = models.BooleanField(default=True)
    
    created_date = models.DateTimeField(auto_now_add=True)
    expires_date = models.DateTimeField(null=True, blank=True)
    
    class Meta:
        ordering = ['-created_date']
    
    def __str__(self):
        return f"Alert: {self.title} - {self.get_alert_type_display()}"
