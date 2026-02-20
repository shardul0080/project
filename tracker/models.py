from django.conf import settings
from django.db import models
from django.contrib.auth import get_user_model


class UserProfile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    city = models.CharField(max_length=128, blank=True)
    state = models.CharField(max_length=128, blank=True)

    def __str__(self):
        return f"Profile: {self.user.username}"


class EventLog(models.Model):
    EVENT_LOGIN = 'login'
    EVENT_BUTTON = 'button_click'
    EVENT_CHOICES = [
        (EVENT_LOGIN, 'Login'),
        (EVENT_BUTTON, 'Button Click'),
    ]

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    event_type = models.CharField(max_length=32, choices=EVENT_CHOICES)
    button_name = models.CharField(max_length=128, null=True, blank=True)
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.event_type} @ {self.timestamp.isoformat()}"
