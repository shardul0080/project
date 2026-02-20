from django.db.models import Count
from django.shortcuts import render
from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import EventLog
from .serializers import EventLogCreateSerializer


class EventCreateAPIView(generics.CreateAPIView):
    serializer_class = EventLogCreateSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class AnalyticsSummaryAPIView(APIView):
    permission_classes = [permissions.AllowAny]

    def get(self, request):
        total = EventLog.objects.aggregate(total=Count('id'))['total'] or 0
        button_clicks = EventLog.objects.filter(event_type=EventLog.EVENT_BUTTON).aggregate(count=Count('id'))['count'] or 0
        logins = EventLog.objects.filter(event_type=EventLog.EVENT_LOGIN).aggregate(count=Count('id'))['count'] or 0
        return Response({'total_events': total, 'total_button_clicks': button_clicks, 'total_logins': logins})


class ButtonsAggregatedAPIView(APIView):
    permission_classes = [permissions.AllowAny]

    def get(self, request):
        qs = (
            EventLog.objects.filter(event_type=EventLog.EVENT_BUTTON)
            .exclude(button_name__isnull=True)
            .exclude(button_name__exact='')
            .values('button_name')
            .annotate(count=Count('id'))
            .order_by('-count')
        )
        return Response(list(qs))
