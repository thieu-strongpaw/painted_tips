from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView, CreateView

from .models import PolishItem

class InventoryListView(LoginRequiredMixin, ListView):
    model = PolishItem
    template_name = "inventory/inventory_list.html"
    context_object_name = "items"

    def get_queryset(self):
        return PolishItem.objects.filter(owner=self.request.user)

class PolishCreateView(LoginRequiredMixin, CreateView):
    model = PolishItem
    fields = ["brand", "name", "color", "condition", "notes", "is_for_sale"]
    template_name = "inventory/polish_form.html"
    success_url = reverse_lazy("inventory_list")

    def form_valid(self, form):
        form.instance.owner = self.request.user
        return super().form_valid(form)
