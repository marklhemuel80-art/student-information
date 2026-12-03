from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.db.models import Q

from .scope import get_role


class RoleRequiredMixin(LoginRequiredMixin, UserPassesTestMixin):
    """Only logged-in users whose role is in allowed_roles can use the view.
    Superusers count as 'admin'."""

    allowed_roles = ('admin',)

    def test_func(self):
        return get_role(self.request.user) in self.allowed_roles


class FlashMixin:
    """Shows a success message after a form is saved or a record is deleted."""

    success_message = 'Saved.'

    def form_valid(self, form):
        response = super().form_valid(form)
        messages.success(self.request, self.success_message)
        return response


class SearchMixin:
    """Adds ?q= search to a ListView. Set search_fields on the view."""

    search_fields = []

    def filter_search(self, qs):
        q = self.request.GET.get('q', '').strip()
        if q and self.search_fields:
            cond = Q()
            for field in self.search_fields:
                cond |= Q(**{f'{field}__icontains': q})
            qs = qs.filter(cond)
        return qs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['q'] = self.request.GET.get('q', '').strip()
        return context
