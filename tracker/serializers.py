from rest_framework import serializers
from .models import EventLog


class EventLogCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = EventLog
        fields = ('event_type', 'button_name')

    def validate(self, data):
        event_type = data.get('event_type')
        button_name = data.get('button_name')
        if event_type == EventLog.EVENT_BUTTON and not button_name:
            raise serializers.ValidationError({'button_name': 'This field is required for button_click events.'})
        return data
