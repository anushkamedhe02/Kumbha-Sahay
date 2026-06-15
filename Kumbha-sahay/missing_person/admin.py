from django.contrib import admin
from django.utils.html import format_html
from .models import MissingPerson, MissingPersonInquiry, MissingPersonAlert

@admin.register(MissingPerson)
class MissingPersonAdmin(admin.ModelAdmin):
    list_display = ['name', 'age', 'gender', 'status_badge', 'reporter_name', 'reported_date', 'photo_preview']
    list_filter = ['status', 'gender', 'reported_date', 'age']
    search_fields = ['name', 'reporter_name', 'reporter_phone', 'last_seen_location']
    readonly_fields = ['reported_date', 'updated_date', 'closed_date', 'photo_preview']
    
    fieldsets = (
        ('Personal Information', {
            'fields': ('name', 'age', 'gender', 'photo', 'photo_preview')
        }),
        ('Description & Identifying Features', {
            'fields': ('description', 'identifying_features', 'medical_conditions', 'behavioral_notes')
        }),
        ('Reporter Information', {
            'fields': ('reporter_name', 'reporter_phone', 'reporter_email', 'relationship')
        }),
        ('Last Seen Details', {
            'fields': ('last_seen_location', 'last_seen_time', 'last_seen_description')
        }),
        ('Status & Resolution', {
            'fields': ('status', 'found_location', 'found_description', 'closed_date')
        }),
        ('Admin Management', {
            'fields': ('volunteer_assigned', 'admin_notes', 'reported_date', 'updated_date'),
            'classes': ('collapse',)
        }),
    )
    
    def status_badge(self, obj):
        colors = {
            'reported': '#FFC107',
            'searching': '#FF5722',
            'found': '#4CAF50',
            'closed': '#9E9E9E',
        }
        color = colors.get(obj.status, '#2196F3')
        return format_html(
            '<span style="background-color: {}; color: white; padding: 3px 10px; border-radius: 3px;">{}</span>',
            color,
            obj.get_status_display()
        )
    status_badge.short_description = 'Status'
    
    def photo_preview(self, obj):
        if obj.photo:
            return format_html(
                '<img src="{}" width="150" height="150" style="border-radius: 5px;" />',
                obj.photo.url
            )
        return 'No photo'
    photo_preview.short_description = 'Photo Preview'
    
    actions = ['mark_as_searching', 'mark_as_found', 'mark_as_closed']
    
    def mark_as_searching(self, request, queryset):
        queryset.update(status='searching')
    mark_as_searching.short_description = "Mark selected as Searching"
    
    def mark_as_found(self, request, queryset):
        queryset.update(status='found', closed_date=timezone.now())
    mark_as_found.short_description = "Mark selected as Found"
    
    def mark_as_closed(self, request, queryset):
        queryset.update(status='closed', closed_date=timezone.now())
    mark_as_closed.short_description = "Mark selected as Case Closed"


@admin.register(MissingPersonInquiry)
class MissingPersonInquiryAdmin(admin.ModelAdmin):
    list_display = ['missing_person', 'inquirer_name', 'inquirer_phone', 'location_spotted', 'follow_up_badge', 'created_date']
    list_filter = ['created_date', 'follow_up_needed', 'contacted']
    search_fields = ['missing_person__name', 'inquirer_name', 'inquirer_phone', 'inquiry_text']
    readonly_fields = ['created_date']
    
    fieldsets = (
        ('About Missing Person', {
            'fields': ('missing_person',)
        }),
        ('Inquirer Information', {
            'fields': ('inquirer_name', 'inquirer_phone')
        }),
        ('Sighting Information', {
            'fields': ('location_spotted', 'spotted_time', 'inquiry_text')
        }),
        ('Follow-up Status', {
            'fields': ('follow_up_needed', 'contacted', 'created_date')
        }),
    )
    
    def follow_up_badge(self, obj):
        if obj.follow_up_needed:
            return format_html('<span style="background-color: #FF5722; color: white; padding: 3px 8px; border-radius: 3px;">Needs Follow-up</span>')
        return '✓ Processed'
    follow_up_badge.short_description = 'Status'


@admin.register(MissingPersonAlert)
class MissingPersonAlertAdmin(admin.ModelAdmin):
    list_display = ['title', 'missing_person', 'alert_type_badge', 'broadcast_status', 'created_date']
    list_filter = ['alert_type', 'broadcast_to_volunteers', 'created_date']
    search_fields = ['title', 'message', 'missing_person__name']
    readonly_fields = ['created_date']
    
    def alert_type_badge(self, obj):
        colors = {
            'urgent': '#F44336',
            'normal': '#2196F3',
            'low': '#4CAF50',
        }
        color = colors.get(obj.alert_type, '#2196F3')
        return format_html(
            '<span style="background-color: {}; color: white; padding: 3px 8px; border-radius: 3px;">{}</span>',
            color,
            obj.get_alert_type_display()
        )
    alert_type_badge.short_description = 'Alert Type'
    
    def broadcast_status(self, obj):
        if obj.broadcast_to_volunteers:
            return format_html('<span style="color: green;">📣 Broadcasting</span>')
        return '🔇 Not Broadcasting'
    broadcast_status.short_description = 'Broadcast Status'

from django.utils import timezone
