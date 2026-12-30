from django.contrib import admin
from .models import Todolist
# Register your models here.

class TodolistAdmin(admin.ModelAdmin):
   list_display = ['id','title','completed']
   search_fields = ['title']                    # Todolist.objects.filter(title='new',description)
   list_filter = ['completed']                  # Todolist.objects.filter(title='new',description)
   list_editable = ['completed']
   list_per_page = 5

admin.site.register(Todolist,TodolistAdmin)