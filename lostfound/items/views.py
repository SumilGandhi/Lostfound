from django.shortcuts import get_object_or_404, redirect, render
from django.views.generic import ListView, DetailView, CreateView
from django.urls import reverse_lazy
from django.contrib import messages

from .models import Item
from .forms import ItemForm


class ItemListView(ListView):
    model = Item
    template_name = 'items/item_list.html'
    context_object_name = 'items'

    def get_queryset(self):
        qs = super().get_queryset().filter()
        kind = self.request.GET.get('kind')
        status = self.request.GET.get('status')
        if kind in ('lost', 'found'):
            qs = qs.filter(kind=kind)
        if status in (Item.STATUS_OPEN, Item.STATUS_VERIFIED, Item.STATUS_RESOLVED):
            qs = qs.filter(status=status)
        return qs


class ItemDetailView(DetailView):
    model = Item
    template_name = 'items/item_detail.html'


class ItemCreateView(CreateView):
    model = Item
    form_class = ItemForm
    template_name = 'items/item_form.html'

    def form_valid(self, form):
        # If a user is authenticated, attach them as reporter; otherwise leave null
        if hasattr(self.request, 'user') and self.request.user.is_authenticated:
            form.instance.reporter = self.request.user
        messages.success(self.request, 'Report submitted successfully.')
        return super().form_valid(form)


def staff_required(user):
    return user.is_active and (user.is_staff or user.groups.filter(name='Faculty').exists())


def mark_verified(request, pk):
    item = get_object_or_404(Item, pk=pk)
    item.status = Item.STATUS_VERIFIED
    # set verified_by if there's an authenticated user
    if hasattr(request, 'user') and request.user.is_authenticated:
        item.verified_by = request.user
    item.save()
    messages.success(request, 'Item marked as verified.')
    return redirect(item.get_absolute_url())


def mark_resolved(request, pk):
    item = get_object_or_404(Item, pk=pk)
    item.status = Item.STATUS_RESOLVED
    if hasattr(request, 'user') and request.user.is_authenticated:
        item.resolved_by = request.user
    item.save()
    messages.success(request, 'Item marked as resolved.')
    return redirect(item.get_absolute_url())
