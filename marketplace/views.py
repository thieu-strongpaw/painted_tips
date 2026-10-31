from django.views.generic import ListView, DetailView
from inventory.models import PolishItem


class MarketplaceListView(ListView):
    model = PolishItem
    template_name = "marketplace/marketplace_list.html"
    context_object_name = "items"

    def get_queryset(self):
        return PolishItem.objects.filter(is_for_sale=True)


class MarketplaceDetailView(DetailView):
    model = PolishItem
    template_name = "marketplace/marketplace_detail.html"
    context_object_name = "item"

    def get_queryset(self):
        return PolishItem.objects.filter(is_for_sale=True)
