from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView

from notes.forms import NoteForm
from .models import Note
from django.contrib.auth.mixins import LoginRequiredMixin

# Create your views here.

class NoteList(LoginRequiredMixin, ListView):
    template_name = 'notes/list.html'
    model = Note
# If context is not defined django create it with the name of model "note" and the generic view this case is ListView
# note_list



class NoteCreate(LoginRequiredMixin, CreateView):
    template_name = 'notes/create.html'
    form_class = NoteForm
    success_url = reverse_lazy('note_list')

class NoteUpdate(LoginRequiredMixin, UpdateView):
    model = Note
    template_name = 'notes/update.html'
    form_class = NoteForm
    success_url = reverse_lazy('note_list')


class NoteDelete(LoginRequiredMixin, DeleteView):
  model = Note
  template_name = 'notes/delete.html'
  success_url = reverse_lazy('note_list')