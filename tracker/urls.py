from django.urls import path
from .views import EventCreateAPIView, AnalyticsSummaryAPIView, ButtonsAggregatedAPIView

urlpatterns = [
    path('events/', EventCreateAPIView.as_view(), name='api-events'),
    #http://localhost:8000/api/analytics/summary/
    path('analytics/summary/', AnalyticsSummaryAPIView.as_view(), name='api-analytics-summary'),
    #http://localhost:8000/api/analytics/buttons/
    path('analytics/buttons/', ButtonsAggregatedAPIView.as_view(), name='api-analytics-buttons'),
]
