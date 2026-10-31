from django.urls import path 
from .views import MarketplaceListView, MarketplaceDetailView

urlpatterns = [
        path("", MarketplaceListView.as_view(), name="marketplace_list"),
        path("<int:pk>/", MarketplaceDetailView.as_view(), name="marketplace_detail"),
        ]
