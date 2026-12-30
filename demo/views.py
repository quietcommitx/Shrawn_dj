from django.shortcuts import render
from django.http import HttpResponse
from .models import Todolist
# Create your views here.

# def home(request):
#    people = [
#       {
#          "name":"Ram",
#          "age": 50, 
#          "address": "Kathmandu"
#       },
#       {
#          "name":"Sita",
#          "age": 60, 
#          "address": "BKT"
#       },
#       {
#          "name":"Hari",
#          "age": 30, 
#          "address": "Butwal"
#       },
#       {
#          "name":"Gopal",
#          "age": 15, 
#          "address": "Butwal"
#       },
#       {
#                "name":"Dia",
#                "age": 13, 
#                "address": "ktm"
#             }
#    ]
#    context = {
#       "title" : "HOMEPAGE",
#       "h1" : "Welcome to home page.",
#       "p": "paragraphs",
#       "people": people
#    }
#    # return HttpResponse("This is the home page of the demo app.")
#    return render(request, 'home.html', context)


# def index(request):
#    context = {
#       "title" : "INDEX PAGE",
#       "h1" : "Welcome to index page.",
#    }
#    return render(request, 'index.html', context)

# about_us, contact_us, introduction, index 
# create function and url

def todolist(request):
   tasks = Todolist.objects.all()
   total = tasks.count()
   completed = Todolist.objects.filter(completed= True).count()
   incompleted = Todolist.objects.filter(completed= False).count()
   context = {
      'title': 'List of Tasks',
      'total': total,
      'completed':completed,
      'incomplete':incompleted,
      'tasks': tasks
   }
   return render(request, 'task.html', context)

# PUT:
#    title with previous data
#    description with previous data
#    status with updated data

# PATCH:
#    status = True

# todo:
# function, url for create
# create a html page containing form for Task creation