from django.contrib import admin
from .models import UserProfile, EventLog


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'city', 'state')


@admin.register(EventLog)
class EventLogAdmin(admin.ModelAdmin):
    list_display = ('user', 'event_type', 'button_name', 'timestamp')
    list_filter = ('event_type', 'timestamp')
    search_fields = ('user__username', 'button_name')
