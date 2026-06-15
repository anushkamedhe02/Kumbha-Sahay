from django.contrib import admin
from .models import Accommodation, Booking


@admin.register(Accommodation)
class AccommodationAdmin(admin.ModelAdmin):
	list_display = ('name', 'type', 'address', 'capacity', 'available', 'price_per_night')
	list_filter = ('type',)
	search_fields = ('name', 'address')


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
	list_display = ('id', 'accommodation', 'name', 'phone', 'check_in', 'check_out', 'status', 'created_at')
	list_filter = ('status', 'accommodation')
	search_fields = ('name', 'email', 'phone', 'accommodation__name')
