from django.urls import path
from .views import InventoryListView, PolishCreateView

urlpatterns = [
        path("", InventoryListView.as_view(), name="inventory_list"),
        path("add/", PolishCreateView.as_view(), name="polish_add"),
        ]
