from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from .models import Contact

class ContactListView(ListView):
    model = Contact
    template_name = 'contacts_app/contact_list.html'
    context_object_name = 'contacts'
    ordering = ['-created_at']

class ContactCreateView(CreateView):
    model = Contact
    template_name = 'contacts_app/contact_form.html'
    fields = ['name', 'email', 'phone', 'note']
    success_url = reverse_lazy('contact_list')

class ContactUpdateView(UpdateView):
    model = Contact
    template_name = 'contacts_app/contact_form.html'
    fields = ['name', 'email', 'phone', 'note']
    success_url = reverse_lazy('contact_list')

class ContactDeleteView(DeleteView):
    model = Contact
    template_name = 'contacts_app/contact_confirm_delete.html'
    success_url = reverse_lazy('contact_list')
