# To create the source 
python -m pip freeze > requirements.txt

# Steps for Class 5 

# - local - not for class
- create venv
- activate
- install requirements: python -m pip install -r requirements.txt



------------------------

# Roll call and stand up
Welcome students, 
explain that you will give them 5 mins for they to create the plan for the class

## explain your plain
explain that you will create a new app (notes)
and will implement List and Create funcionality
they can follow you or not, is their decission


## Do the roll call
When calling each student, ask then what is the plan for the class
they should tell you what are they planning to work on today


------------------------


# Create Notes app
Explain to student that we will do a notes app as a recap on CRUD funcionality.
They can follow exactly or then can create an app and models for their projects.

## create app
python3 manage.py startapp notes

## register app
register the app on settings.py

## create notes > urls.py
```python

from django.urls import path
from . import views

urlpatterns = [
]

```

## register urls with config > urls
```python
path('notes/', include('notes.urls')),
```

## install pillow
django does not support image on models,
install pillow for that:
python3 -m pip install pillow


## create the model
```python

from django.db import models

class Note(models.Model):
    title = models.CharField(max_length=50)
    content = models.TextField()
    image = models.ImageField(upload_to="media/notes/",blank=True, null=True)
    created_on = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

``` 

## make migrations
Explain that every time they change anything on models
they need to run migrations:
python3 manage.py makemigrations
python3 manage.py migrate


## add the model to admin.py
```python

from django.contrib import admin
from . import models

admin.site.register(models.Note)

```

## create a super user
python3 manage.py createsuperuser


## Run it, go to admin and create a few records



------------------------


# Create list view

from django.shortcuts import render
from django.views.generic import ListView, CreateView
from .models import Note
from .forms import NoteForm
from django.urls import reverse_lazy

class NoteList(ListView):
    template_name = "notes/list.html"
    model = Note

## create the list view
## create the template
template/notes/list.html


## create the url
## create notes > urls.py


from django.urls import path
from . import views

urlpatterns = [
     path("", views.NoteList.as_view(), name="note_list"),
]

## Test: http://127.0.0.1:8000/

## 

## create notes.css
Add some simple rules for it to look better
## Test again


###  Common issue:
if the image is not loading, check config > urls.py
at the end should have:
``` 
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
```

------------------------


# Create the create view
class NoteCreate(CreateView):
    template_name  = "notes/create.html"
    form_class = NoteForm
    success_url = reverse_lazy("note_list")


## create the form

from django import forms
from .models import Note

class NoteForm(forms.ModelForm):
    class Meta:
        model = Note
        fields = ['title', 'content', 'image'] # files the user will input




## create the view

from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView

from notes.forms import NoteForm
from .models import Note
from django.contrib.auth.mixins import LoginRequiredMixin


class NoteList(LoginRequiredMixin, ListView):
    template_name = 'notes/list.html'
    model = Note

class NoteCreate(LoginRequiredMixin,CreateView):
    template_name  = "notes/create.html"
    form_class = NoteForm
    success_url = reverse_lazy("note_list")

## create the template

## Update your urls.py
from django.urls import path
from . import views

urlpatterns = [
    path("", views.NoteList.as_view(), name="note_list"),
    path("create/", views.NoteCreate.as_view(), name="note_create"),
]
## Test: http://127.0.0.1:8000/notes/create

### common issue:
the image is not being saved because the form is missing the enctype


------------------------

# Students to improve
ask students to dedicate some time to improve the presentation


------------------------


# Rest of the class
the rest of the class is just being there
in case students have any question/issue with their capstone